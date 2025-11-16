"""
Automated Job Card Updater - PoC
Single-file FastAPI app that trains a simple NLP+ML model on historical job records
and exposes endpoints to predict issue/fix and (optionally) update job cards via an API.

Usage:
  1. Prepare historical CSV with columns: job_id, technician_notes, parts_used, issue_label, fix_label
     - parts_used should be semicolon-separated part codes/names, e.g. "P123;P456"
  2. pip install -r requirements.txt
  3. Run: python automate_jobcard_solution.py --train historical.csv
  4. Start API: uvicorn automate_jobcard_solution:app --reload --port 8000
  5. POST /predict with JSON: {"technician_notes": "...", "parts_used": ["P123","P456"]}
"""

from typing import List, Optional, Dict, Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import pandas as pd
import joblib
import argparse
import os
import json
import uvicorn
import numpy as np

# -----------------------
# Config paths
# -----------------------
MODEL_PATH = "jobcard_model.joblib"
VEC_PATH = "jobcard_vectorizer.joblib"
HIST_PATH = "historical_sample.csv"

# -----------------------
# FastAPI setup
# -----------------------
app = FastAPI(title="Job Card Auto-updater PoC")

# -----------------------
# API Data models
# -----------------------
class PredictRequest(BaseModel):
    technician_notes: str
    parts_used: Optional[List[str]] = []
    job_id: Optional[str] = None

class PredictResponse(BaseModel):
    suggested_issue: str
    suggested_fix: str
    confidence: float
    reason: str
    metadata: Optional[Dict[str, Any]] = None

# -----------------------
# Helper functions
# -----------------------
def _normalize_parts(parts: List[str]) -> str:
    return " ".join(p.strip().replace("_", " ") for p in parts if p)

def _make_text(notes: str, parts: List[str]) -> str:
    """Combine notes and parts into a single text field for vectorization."""
    return notes + " \nParts: " + _normalize_parts(parts)

# -----------------------
# In-memory holders
# -----------------------
_model: Optional[Pipeline] = None
_vectorizer: Optional[TfidfVectorizer] = None
_history_df: Optional[pd.DataFrame] = None

# -----------------------
# Load existing model
# -----------------------
def load_model_if_exists():
    global _model, _vectorizer, _history_df
    if os.path.exists(MODEL_PATH) and os.path.exists(VEC_PATH):
        _model = joblib.load(MODEL_PATH)
        _vectorizer = joblib.load(VEC_PATH)
        print("✅ Loaded model and vectorizer from disk.")
    else:
        print("⚠️ No pre-trained model found. Train with --train <historical.csv>")

    if os.path.exists(HIST_PATH):
        _history_df = pd.read_csv(HIST_PATH)
        print(f"✅ Loaded historical data from {HIST_PATH}")

# -----------------------
# Training function
# -----------------------
def train_and_save(historical_csv: str, save_paths=True):
    df = pd.read_csv(historical_csv)
    required = ["technician_notes", "parts_used", "fix_label"]
    for c in required:
        if c not in df.columns:
            raise ValueError(f"Column {c} missing from {historical_csv}")

    # Preprocess
    df = df.dropna(subset=["technician_notes", "parts_used", "fix_label"]).copy()
    df["parts_list"] = df["parts_used"].apply(lambda s: [p.strip() for p in str(s).split(";") if p.strip()])
    df["text"] = df.apply(lambda r: _make_text(r["technician_notes"], r["parts_list"]), axis=1)

    X = df["text"].values
    y = df["fix_label"].values

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.15, random_state=42)

    vec = TfidfVectorizer(ngram_range=(1,2), max_features=20000)
    clf = LogisticRegression(max_iter=1000)

    pipeline = Pipeline([("tfidf", vec), ("clf", clf)])
    pipeline.fit(X_train, y_train)

    preds = pipeline.predict(X_test)
    print("Classification report for 'fix_label':")
    print(classification_report(y_test, preds, zero_division=0))

    if save_paths:
        joblib.dump(pipeline, MODEL_PATH)
        joblib.dump(pipeline.named_steps["tfidf"], VEC_PATH)
        # save the full historical dataset for nearest-neighbor fallback
        df_sample = df[["technician_notes", "parts_used", "fix_label", "issue_label", "text"]].copy()
        df_sample.to_csv(HIST_PATH, index=False)
        print(f"✅ Saved model, vectorizer, and full historical data to disk")

    return pipeline, df

# -----------------------
# Prediction utilities
# -----------------------
def predict_from_text(notes: str, parts: List[str]):
    global _model, _vectorizer, _history_df
    if _model is None:
        raise RuntimeError("Model not loaded. Train or load a model first.")

    text = _make_text(notes, parts)
    proba = None
    suggested_fix = None
    confidence = 0.0

    # Model predict_proba
    try:
        probs = _model.predict_proba([text])[0]
        classes = _model.classes_
        idx = int(np.argmax(probs))
        suggested_fix = classes[idx]
        confidence = float(probs[idx])
        proba = dict(zip(classes.tolist(), probs.tolist()))
        reason = "Model prediction (tf-idf + logistic regression)."
    except Exception:
        suggested_fix = _model.predict([text])[0]
        confidence = 0.0
        reason = "Model prediction (no probability available)."

    # Nearest historical match fallback
    nn_reason = None
    nn_match = None
    if _history_df is not None and len(_history_df) > 0 and _vectorizer is not None:
        hist_texts = _history_df["text"].astype(str).tolist()
        hist_vecs = _vectorizer.transform(hist_texts)
        q_vec = _vectorizer.transform([text])
        sims = (hist_vecs @ q_vec.T).toarray().ravel()
        best_idx = int(np.argmax(sims))
        best_sim = float(sims[best_idx])
        if best_sim > 0.25:
            nn_match = {
                "hist_fix": _history_df.iloc[best_idx]["fix_label"],
                "hist_issue": _history_df.iloc[best_idx].get("issue_label", ""),
                "similarity": best_sim,
                "hist_parts": _history_df.iloc[best_idx]["parts_used"]
            }
            nn_reason = f"Nearest historical match with similarity {best_sim:.2f}"
            if confidence < 0.6 and best_sim > 0.5:
                suggested_fix = nn_match["hist_fix"]
                confidence = max(confidence, best_sim)
                reason += " Fallback to nearest historical match."

    return {
        "suggested_fix": suggested_fix,
        "confidence": confidence,
        "proba": proba,
        "nn_match": nn_match,
        "reason": reason
    }

# -----------------------
# Placeholder for updating job card
# -----------------------
def update_job_card(job_id: str, suggested_issue: str, suggested_fix: str, api_credentials: Optional[dict]=None, dry_run=True):
    payload = {
        "job_id": job_id,
        "issue": suggested_issue,
        "fix": suggested_fix
    }
    if dry_run:
        print("DRY RUN - would update job card with:", json.dumps(payload))
        return {"status": "dry_run", "payload": payload}
    else:
        raise NotImplementedError("Implement update_job_card integration for your systems")

# -----------------------
# FastAPI endpoints
# -----------------------
@app.on_event("startup")
def startup_load():
    load_model_if_exists()

@app.get("/")
def home():
    return {"message": "Welcome to Job Card Auto-Updater API. Use /docs to test endpoints."}

@app.post("/predict", response_model=PredictResponse)
def predict_endpoint(req: PredictRequest):
    try:
        res = predict_from_text(req.technician_notes, req.parts_used or [])
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    # Extract short issue
    suggested_issue = None
    if res.get("nn_match"):
        suggested_issue = res["nn_match"].get("hist_issue") or ""
    if not suggested_issue:
        suggested_issue = " ".join(req.technician_notes.strip().split()[:8])

    response = {
        "suggested_issue": suggested_issue,
        "suggested_fix": res["suggested_fix"],
        "confidence": float(res.get("confidence", 0.0)),
        "reason": res.get("reason", ""),
        "metadata": {
            "proba": res.get("proba"),
            "nn_match": res.get("nn_match")
        }
    }
    return response

@app.post("/apply")
def apply_update(req: PredictRequest, confirm: bool = False):
    """Predict and optionally apply update to job card."""
    res = predict_from_text(req.technician_notes, req.parts_used or [])
    suggested_issue = res.get("nn_match", {}).get("hist_issue") or "Auto-extracted"

    update_resp = update_job_card(
        job_id=req.job_id or "unknown",
        suggested_issue=suggested_issue,
        suggested_fix=res["suggested_fix"],
        dry_run=(not confirm)
    )
    return {"prediction": res, "update": update_resp}

# -----------------------
# CLI: train model or serve sample
# -----------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train or run Job Card Auto-updater PoC")
    parser.add_argument("--train", type=str, help="Path to historical CSV to train model")
    parser.add_argument("--serve-sample", action="store_true", help="Create a small sample dataset to test")
    args = parser.parse_args()

    if args.serve_sample:
        if os.path.exists(HIST_PATH):
            print(f"Sample historical file already exists at {HIST_PATH}")
        else:
            sample = pd.DataFrame([
                {"job_id": "J001", "technician_notes": "Car won't start, battery completely dead", "parts_used": "BATTERY-12V;TERMINAL", "issue_label": "Battery failure", "fix_label": "Replace battery"},
                {"job_id": "J002", "technician_notes": "Brake pedal spongy, fluid low", "parts_used": "BRAKE_PAD;BRAKE_FLUID", "issue_label": "Brake fluid leak", "fix_label": "Top up fluid and bleed"},
                {"job_id": "J003", "technician_notes": "Strange noise from front left when turning", "parts_used": "WHEEL_BEARING_FL;CV_JOINT", "issue_label": "Worn wheel bearing", "fix_label": "Replace wheel bearing"},
                {"job_id": "J004", "technician_notes": "AC not cooling, compressor not engaging", "parts_used": "AC_COMPRESSOR;FUSE_AC", "issue_label": "AC compressor fault", "fix_label": "Replace compressor"},
            ])
            sample.to_csv(HIST_PATH, index=False)
            print(f"Wrote sample historical CSV to {HIST_PATH}")
    elif args.train:
        model, df = train_and_save(args.train)
        print("Training finished.")
    else:
        print("No action specified. Try --train historical.csv or --serve-sample")
