import pandas as pd

# Generate synthetic historical dataset for job card automation PoC

data = [
    {"job_id": "J001", "technician_notes": "Car won't start, battery completely dead.", "parts_used": "BATTERY-12V;TERMINAL", "issue_label": "Battery failure", "fix_label": "Replace battery"},
    {"job_id": "J002", "technician_notes": "Brake pedal feels soft and fluid level is low.", "parts_used": "BRAKE_PAD;BRAKE_FLUID", "issue_label": "Brake fluid leak", "fix_label": "Top up brake fluid and bleed system"},
    {"job_id": "J003", "technician_notes": "Strange grinding noise when braking from front wheels.", "parts_used": "BRAKE_PAD;BRAKE_DISC", "issue_label": "Worn brake pads", "fix_label": "Replace brake pads and resurface discs"},
    {"job_id": "J004", "technician_notes": "AC not cooling, compressor not engaging.", "parts_used": "AC_COMPRESSOR;FUSE_AC", "issue_label": "AC compressor fault", "fix_label": "Replace compressor and fuse"},
    {"job_id": "J005", "technician_notes": "Engine overheating even after coolant refill.", "parts_used": "RADIATOR;THERMOSTAT", "issue_label": "Cooling system failure", "fix_label": "Replace radiator and thermostat"},
    {"job_id": "J006", "technician_notes": "Headlights not working, bulbs recently replaced.", "parts_used": "HEADLIGHT_FUSE;SWITCH", "issue_label": "Electrical wiring fault", "fix_label": "Check wiring and replace fuse"},
    {"job_id": "J007", "technician_notes": "Steering pulling to the left side when driving.", "parts_used": "TIE_ROD;ALIGNMENT_KIT", "issue_label": "Wheel alignment issue", "fix_label": "Perform wheel alignment and replace tie rod"},
    {"job_id": "J008", "technician_notes": "Engine misfiring, poor acceleration and rough idle.", "parts_used": "SPARK_PLUG;IGNITION_COIL", "issue_label": "Ignition system fault", "fix_label": "Replace spark plugs and ignition coil"},
    {"job_id": "J009", "technician_notes": "Transmission slipping between gears.", "parts_used": "TRANSMISSION_FLUID;FILTER", "issue_label": "Low transmission fluid", "fix_label": "Change transmission fluid and filter"},
    {"job_id": "J010", "technician_notes": "Battery drains overnight, even when car is off.", "parts_used": "ALTERNATOR;BATTERY_CABLE", "issue_label": "Alternator not charging", "fix_label": "Replace alternator and inspect battery cables"}
]

# Convert to DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("historical_sample.csv", index=False)
print("✅ historical_sample.csv created successfully with 10 example job records.")
