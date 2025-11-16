# """
# Automated Job Card Updater - PoC
# Single-file FastAPI app that trains a simple NLP+ML model on historical job records
# and exposes endpoints to predict issue/fix and (optionally) update job cards via an API.

# Usage:
#   1. Prepare historical CSV with columns: job_id, technician_notes, parts_used, issue_label, fix_label
#      - parts_used should be semicolon-separated part codes/names, e.g. "P123;P456"
#   2. pip install -r requirements.txt
#   3. Run: python automate_jobcard_solution.py --train historical.csv
#   4. Start API: uvicorn automate_jobcard_solution:app --reload --port 8000
#   5. POST /predict with JSON: {"technician_notes": "...", "parts_used": ["P123","P456"]}

# This is a PoC: replace the `update_job_card` placeholder with your company's API call.
# """

# from typing import List, Optional, Dict, Any
# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.linear_model import LogisticRegression
# from sklearn.pipeline import Pipeline
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import classification_report
# import pandas as pd
# import joblib
# import argparse
# import os
# import json
# import uvicorn
# import numpy as np

# MODEL_PATH = "jobcard_model.joblib"
# VEC_PATH = "jobcard_vectorizer.joblib"
# HIST_PATH = "historical_sample.csv"

# app = FastAPI(title="Job Card Auto-updater PoC")

# # -----------------------
# # Data model for API
# # -----------------------
# class PredictRequest(BaseModel):
#     technician_notes: str
#     parts_used: Optional[List[str]] = []
#     job_id: Optional[str] = None

# class PredictResponse(BaseModel):
#     suggested_issue: str
#     suggested_fix: str
#     confidence: float
#     reason: str
#     metadata: Optional[Dict[str, Any]] = None

# # -----------------------
# # Helper functions
# # -----------------------

# def _normalize_parts(parts: List[str]) -> str:
#     return " ".join(p.strip().replace("_", " ") for p in parts if p)


# def _make_text(notes: str, parts: List[str]) -> str:
#     """Combine notes and parts into a single text field for vectorization."""
#     return notes + " \nParts: " + _normalize_parts(parts)

# # Simple in-memory holders for model + vectorizer
# _model: Optional[Pipeline] = None
# _vectorizer: Optional[TfidfVectorizer] = None
# _history_df: Optional[pd.DataFrame] = None


# def load_model_if_exists():
#     global _model, _vectorizer, _history_df
#     if os.path.exists(MODEL_PATH) and os.path.exists(VEC_PATH):
#         _model = joblib.load(MODEL_PATH)
#         _vectorizer = joblib.load(VEC_PATH)
#         print("Loaded model and vectorizer from disk.")
#     else:
#         print("No pre-trained model found. Train with --train <historical.csv>")

#     if os.path.exists(HIST_PATH):
#         _history_df = pd.read_csv(HIST_PATH)


# # -----------------------
# # Training function
# # -----------------------

# def train_and_save(historical_csv: str, save_paths=True):
#     """Train a simple pipeline to predict fix_label from notes+parts.
#     historical_csv must contain columns: technician_notes, parts_used, fix_label, issue_label (issue optional)
#     parts_used is semicolon-separated.
#     """
#     df = pd.read_csv(historical_csv)
#     required = ["technician_notes", "parts_used", "fix_label"]
#     for c in required:
#         if c not in df.columns:
#             raise ValueError(f"Column {c} missing from {historical_csv}")

#     # Preprocess
#     df = df.dropna(subset=["technician_notes", "parts_used", "fix_label"]).copy()
#     df["parts_list"] = df["parts_used"].apply(lambda s: [p.strip() for p in str(s).split(";") if p.strip()])
#     df["text"] = df.apply(lambda r: _make_text(r["technician_notes"], r["parts_list"]), axis=1)

#     X = df["text"].values
#     y = df["fix_label"].values

#     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.15, random_state=42)

#     vec = TfidfVectorizer(ngram_range=(1,2), max_features=20000)
#     clf = LogisticRegression(max_iter=1000)

#     pipeline = Pipeline([("tfidf", vec), ("clf", clf)])
#     pipeline.fit(X_train, y_train)

#     preds = pipeline.predict(X_test)
#     print("Classification report for 'fix_label':")
#     print(classification_report(y_test, preds, zero_division=0))

#     if save_paths:
#         joblib.dump(pipeline, MODEL_PATH)
#         # vectorizer is inside pipeline but also save separately for convenience
#         joblib.dump(pipeline.named_steps["tfidf"], VEC_PATH)
#         # save a small historical copy for nearest-neighbor fallback
#         df_sample = df[["technician_notes", "parts_used", "fix_label", "issue_label", "text"]].head(5000)
#         df_sample.to_csv(HIST_PATH, index=False)
#         print(f"Saved model to {MODEL_PATH}, vectorizer to {VEC_PATH}, history sample to {HIST_PATH}")

#     return pipeline, df

# # -----------------------
# # Prediction utilities
# # -----------------------

# def predict_from_text(notes: str, parts: List[str]):
#     global _model, _vectorizer, _history_df
#     if _model is None:
#         raise RuntimeError("Model not loaded. Train or load a model first.")

#     text = _make_text(notes, parts)
#     proba = None
#     suggested_fix = None
#     confidence = 0.0

#     # Use pipeline predict_proba if available
#     try:
#         probs = _model.predict_proba([text])[0]
#         classes = _model.classes_
#         idx = int(np.argmax(probs))
#         suggested_fix = classes[idx]
#         confidence = float(probs[idx])
#         proba = dict(zip(classes.tolist(), probs.tolist()))
#         reason = "Model prediction (tf-idf + logistic regression)."
#     except Exception:
#         # Fallback to predict()
#         suggested_fix = _model.predict([text])[0]
#         confidence = 0.0
#         proba = None
#         reason = "Model prediction (no probability available)."

#     # Add a NN-based fallback: find the most similar historical text
#     nn_reason = None
#     nn_match = None
#     if _history_df is not None and len(_history_df) > 0 and _vectorizer is not None:
#         hist_texts = _history_df["text"].astype(str).tolist()
#         # vectorize
#         hist_vecs = _vectorizer.transform(hist_texts)
#         q_vec = _vectorizer.transform([text])
#         sims = (hist_vecs @ q_vec.T).toarray().ravel()
#         best_idx = int(np.argmax(sims))
#         best_sim = float(sims[best_idx])
#         if best_sim > 0.25:  # threshold
#             nn_match = {
#                 "hist_fix": _history_df.iloc[best_idx]["fix_label"],
#                 "hist_issue": _history_df.iloc[best_idx].get("issue_label", ""),
#                 "similarity": best_sim,
#                 "hist_parts": _history_df.iloc[best_idx]["parts_used"]
#             }
#             nn_reason = f"Nearest historical match with similarity {best_sim:.2f}"
#             # if nn suggests different fix with high similarity and model low confidence, prefer nn
#             if confidence < 0.6 and best_sim > 0.5:
#                 suggested_fix = nn_match["hist_fix"]
#                 confidence = max(confidence, best_sim)
#                 reason += " Fallback to nearest historical match."

#     return {
#         "suggested_fix": suggested_fix,
#         "confidence": confidence,
#         "proba": proba,
#         "nn_match": nn_match,
#         "reason": reason
#     }

# # -----------------------
# # Placeholder for updating job card in the company's system
# # -----------------------

# def update_job_card(job_id: str, suggested_issue: str, suggested_fix: str, api_credentials: Optional[dict]=None, dry_run=True):
#     """Replace this with integration to the real job-card system (REST API, DB update, RPA trigger, etc.)
#     For security, never hard-code credentials; use a secrets manager.
#     """
#     payload = {
#         "job_id": job_id,
#         "issue": suggested_issue,
#         "fix": suggested_fix
#     }
#     # Example: POST to internal API
#     # resp = requests.post("https://internal.company/api/jobcard/update", json=payload, headers={"Authorization": "Bearer ..."})
#     if dry_run:
#         print("DRY RUN - would update job card with:", json.dumps(payload))
#         return {"status": "dry_run", "payload": payload}
#     else:
#         # Implement actual call
#         raise NotImplementedError("Implement update_job_card integration for your systems")

# # -----------------------
# # FastAPI endpoints
# # -----------------------

# @app.on_event("startup")
# def startup_load():
#     load_model_if_exists()


# @app.post("/predict", response_model=PredictResponse)
# def predict_endpoint(req: PredictRequest):
#     """Predict suggested issue/fix for given notes and parts."""
#     try:
#         res = predict_from_text(req.technician_notes, req.parts_used or [])
#     except RuntimeError as e:
#         raise HTTPException(status_code=500, detail=str(e))

#     # We currently only predict fix_label. For issue, we attempt to extract a short issue by heuristics.
#     suggested_issue = None
#     if res.get("nn_match"):
#         suggested_issue = res["nn_match"].get("hist_issue") or ""
#     if not suggested_issue:
#         # heuristic: take first sentence up to 8 words
#         suggested_issue = " ".join(req.technician_notes.strip().split()[:8])

#     response = {
#         "suggested_issue": suggested_issue,
#         "suggested_fix": res["suggested_fix"],
#         "confidence": float(res.get("confidence", 0.0)),
#         "reason": res.get("reason", ""),
#         "metadata": {
#             "proba": res.get("proba"),
#             "nn_match": res.get("nn_match")
#         }
#     }
#     return response


# @app.post("/apply")
# def apply_update(req: PredictRequest, confirm: bool = False):
#     """Predict and optionally apply update to job card. By default dry-run.
#     Use ?confirm=true to actually call the integration (if implemented).
#     """
#     res = predict_from_text(req.technician_notes, req.parts_used or [])
#     suggested_issue = res.get("nn_match", {}).get("hist_issue") or "Auto-extracted"

#     update_resp = update_job_card(job_id=req.job_id or "unknown", suggested_issue=suggested_issue, suggested_fix=res["suggested_fix"], dry_run=(not confirm))
#     return {"prediction": res, "update": update_resp}

# # -----------------------
# # CLI: train model or serve sample
# # -----------------------

# if __name__ == "__main__":
#     parser = argparse.ArgumentParser(description="Train or run Job Card Auto-updater PoC")
#     parser.add_argument("--train", type=str, help="Path to historical CSV to train model")
#     parser.add_argument("--serve-sample", action="store_true", help="Create a small sample dataset to test")
#     args = parser.parse_args()

#     if args.serve_sample:
#         # create a small sample if not exists
#         if os.path.exists(HIST_PATH):
#             print(f"Sample historical file already exists at {HIST_PATH}")
#         else:
#             sample = pd.DataFrame([
#                 {"job_id": "J001", "technician_notes": "Car won't start, battery completely dead", "parts_used": "BATTERY-12V;TERMINAL", "issue_label": "Battery failure", "fix_label": "Replace battery"},
#                 {"job_id": "J002", "technician_notes": "Brake pedal spongy, fluid low", "parts_used": "BRAKE_PAD;BRAKE_FLUID", "issue_label": "Brake fluid leak", "fix_label": "Top up fluid and bleed"},
#                 {"job_id": "J003", "technician_notes": "Strange noise from front left when turning", "parts_used": "WHEEL_BEARING_FL;CV_JOINT", "issue_label": "Worn wheel bearing", "fix_label": "Replace wheel bearing"},
#                 {"job_id": "J004", "technician_notes": "AC not cooling, compressor not engaging", "parts_used": "AC_COMPRESSOR;FUSE_AC", "issue_label": "AC compressor fault", "fix_label": "Replace compressor"},
#             ])
#             sample.to_csv(HIST_PATH, index=False)
#             print(f"Wrote sample historical CSV to {HIST_PATH}")
#     elif args.train:
#         model, df = train_and_save(args.train)
#         print("Training finished.")
#     else:
#         print("No action specified. Try --train historical.csv or --serve-sample")

# # End of file



"""
Job Card Auto-Updater PoC - Full Version
Enhanced FastAPI app with live CSV updates and Swagger examples.

Usage:
  1. Prepare CSV with columns: job_id, technician_notes, parts_used, issue_label, fix_label
     - parts_used should be semicolon-separated, e.g., "P123;P456"
  2. pip install -r requirements.txt
  3. Run: python automate_jobcard_solution.py --train historical.csv
  4. Start API: uvicorn automate_jobcard_solution:app --reload --port 8000
  5. Use Swagger at http://127.0.0.1:8000/docs
"""

from typing import List, Optional, Dict, Any
from fastapi import FastAPI, HTTPException, Query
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
# Paths & config
# -----------------------
MODEL_PATH = "jobcard_model.joblib"
VEC_PATH = "jobcard_vectorizer.joblib"
HIST_PATH = "historical_sample.csv"
CONFIDENCE_THRESHOLD = 0.6

# -----------------------
# FastAPI app
# -----------------------
app = FastAPI(title="Job Card Auto-Updater PoC")

# -----------------------
# Pydantic models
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
    return notes + " \nParts: " + _normalize_parts(parts)

# -----------------------
# In-memory holders
# -----------------------
_model: Optional[Pipeline] = None
_vectorizer: Optional[TfidfVectorizer] = None
_history_df: Optional[pd.DataFrame] = None

# -----------------------
# Load model & CSV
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
    else:
        _history_df = pd.DataFrame(columns=["job_id","technician_notes","parts_used","issue_label","fix_label","text"])
        print("⚠️ Historical CSV not found. Initialized empty dataframe.")

# -----------------------
# Training
# -----------------------
def train_and_save(historical_csv: str, save_paths=True):
    df = pd.read_csv(historical_csv)
    required = ["technician_notes", "parts_used", "fix_label"]
    for c in required:
        if c not in df.columns:
            raise ValueError(f"Column {c} missing from {historical_csv}")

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
        # save full historical CSV
        df_sample = df[["job_id","technician_notes","parts_used","fix_label","issue_label","text"]].copy()
        df_sample.to_csv(HIST_PATH, index=False)
        print(f"✅ Saved model, vectorizer, and full historical CSV.")

    return pipeline, df

# -----------------------
# Prediction
# -----------------------
def predict_from_text(notes: str, parts: List[str]):
    global _model, _vectorizer, _history_df
    if _model is None:
        raise RuntimeError("Model not loaded. Train or load a model first.")

    text = _make_text(notes, parts)
    proba = None
    suggested_fix = None
    confidence = 0.0

    # Predict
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

    # Nearest historical match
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
                "hist_issue": _history_df.iloc[best_idx].get("issue_label",""),
                "similarity": best_sim,
                "hist_parts": _history_df.iloc[best_idx]["parts_used"]
            }
            if confidence < CONFIDENCE_THRESHOLD and best_sim > 0.5:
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
# Update CSV / job card
# -----------------------
def update_job_card(job_id: str, technician_notes: str, parts_used: List[str],
                    suggested_issue: str, suggested_fix: str, dry_run=True):
    global _history_df
    payload = {
        "job_id": job_id,
        "technician_notes": technician_notes,
        "parts_used": ";".join(parts_used),
        "issue_label": suggested_issue,
        "fix_label": suggested_fix,
        "text": _make_text(technician_notes, parts_used)
    }

    if dry_run:
        print("DRY RUN - would update job card with:", json.dumps(payload))
        return {"status": "dry_run", "payload": payload}
    else:
        # Append to CSV
        _history_df = pd.concat([_history_df, pd.DataFrame([payload])], ignore_index=True)
        _history_df.to_csv(HIST_PATH, index=False)
        print(f"✅ Updated historical CSV with job_id {job_id}")
        return {"status": "updated", "job_id": job_id}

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
    res = predict_from_text(req.technician_notes, req.parts_used or [])
    suggested_issue = res.get("nn_match", {}).get("hist_issue") or " ".join(req.technician_notes.strip().split()[:8])

    return {
        "suggested_issue": suggested_issue,
        "suggested_fix": res["suggested_fix"],
        "confidence": float(res.get("confidence",0.0)),
        "reason": res.get("reason",""),
        "metadata": {
            "proba": res.get("proba"),
            "nn_match": res.get("nn_match")
        }
    }

@app.post("/apply")
def apply_update(req: PredictRequest, confirm: bool = Query(False, description="Set to true to write to CSV")):
    res = predict_from_text(req.technician_notes, req.parts_used or [])
    suggested_issue = res.get("nn_match", {}).get("hist_issue") or "Auto-extracted"

    job_id = req.job_id or f"JOB-{len(_history_df)+1 if _history_df is not None else 1}"

    update_resp = update_job_card(
        job_id=job_id,
        technician_notes=req.technician_notes,
        parts_used=req.parts_used or [],
        suggested_issue=suggested_issue,
        suggested_fix=res["suggested_fix"],
        dry_run=not confirm
    )

    return {"prediction": res, "update": update_resp}

# -----------------------
# CLI: train or serve sample
# -----------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Job Card Auto-Updater PoC")
    parser.add_argument("--train", type=str, help="Train model on CSV")
    parser.add_argument("--serve-sample", action="store_true", help="Create sample CSV")
    args = parser.parse_args()

    if args.serve_sample:
        if os.path.exists(HIST_PATH):
            print(f"Sample historical CSV already exists at {HIST_PATH}")
        else:
            sample = pd.DataFrame([
                {"job_id": "J001", "technician_notes": "Car won't start, battery completely dead",
                 "parts_used": "BATTERY-12V;TERMINAL", "issue_label":"Battery failure","fix_label":"Replace battery"},
                {"job_id": "J002", "technician_notes": "Brake pedal spongy, fluid low",
                 "parts_used": "BRAKE_PAD;BRAKE_FLUID", "issue_label":"Brake fluid leak","fix_label":"Top up fluid and bleed"},
                {"job_id": "J003", "technician_notes": "Strange noise from front left when turning",
                 "parts_used": "WHEEL_BEARING_FL;CV_JOINT", "issue_label":"Worn wheel bearing","fix_label":"Replace wheel bearing"},
                {"job_id": "J004", "technician_notes": "AC not cooling, compressor not engaging",
                 "parts_used": "AC_COMPRESSOR;FUSE_AC", "issue_label":"AC compressor fault","fix_label":"Replace compressor"},
            ])
            sample.to_csv(HIST_PATH, index=False)
            print(f"Wrote sample CSV to {HIST_PATH}")
    elif args.train:
        model, df = train_and_save(args.train)
        print("Training finished.")
    else:
        print("No action specified. Use --train <csv> or --serve-sample")
