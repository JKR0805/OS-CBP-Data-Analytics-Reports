"""
Team 13 — Data Loader & Validator
"""
import json
import pandas as pd
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from api.client import fetch_data

REQUIRED_KEYS = {
    "vehicles": ["vehicle_id", "owner_name", "owner_type", "vehicle_type", "department", "id_number", "phone_number"],
    "violations": ["violation_id", "vehicle_id", "zone_id", "detected_speed_kmph", "speed_limit_kmph", "overspeed_delta_kmph", "severity", "timestamp", "date", "time_of_day", "status"],
    "fines": ["fine_id", "violation_id", "vehicle_id", "amount_inr", "status", "issued_on", "final_amount_inr"],
    "locations": ["zone_id", "zone_name", "speed_limit_kmph", "location_type"],
}

def load_data() -> dict[str, pd.DataFrame | None]:
    frames: dict[str, pd.DataFrame | None] = {}
    
    entities = ["vehicles", "violations", "fines", "locations"]
    
    for name in entities:
        raw = fetch_data(name)
        if raw is None:
            frames[name] = None
            continue
            
        df = pd.DataFrame(raw)
        if name == "violations" and "evidence" in df.columns:
            df = pd.json_normalize(raw, max_level=1)
        if name == "locations" and "coordinates" in df.columns:
            df["latitude"]  = df["coordinates"].apply(lambda c: c.get("latitude") if isinstance(c, dict) else None)
            df["longitude"] = df["coordinates"].apply(lambda c: c.get("longitude") if isinstance(c, dict) else None)
            df.drop(columns=["coordinates"], inplace=True)
        frames[name] = df
    return frames
