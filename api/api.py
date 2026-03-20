import json
from pathlib import Path
from fastapi import FastAPI, HTTPException, Query
from typing import Optional
import sys

# Adjust path so API can find data
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

app = FastAPI(title="Campus Speed API", description="Mock backend Team 13")

def _load_json(name: str):
    path = DATA_DIR / name
    if not path.exists(): return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def _save_json(name: str, data: list):
    path = DATA_DIR / name
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

@app.get("/api/v1/vehicles")
def get_vehicles(owner_type: Optional[str] = None):
    data = _load_json("vehicles.json")
    if owner_type: data = [v for v in data if v.get("owner_type") == owner_type]
    return {"count": len(data), "data": data}

@app.post("/api/v1/vehicles")
def post_vehicle(vehicle: dict):
    data = _load_json("vehicles.json")
    data.append(vehicle)
    _save_json("vehicles.json", data)
    return {"status": "success", "message": "Vehicle added successfully"}

@app.get("/api/v1/locations")
def get_locations(): return {"data": _load_json("locations.json")}

@app.post("/api/v1/locations")
def post_location(location: dict):
    data = _load_json("locations.json")
    data.append(location)
    _save_json("locations.json", data)
    return {"status": "success", "message": "Location added successfully"}

@app.get("/api/v1/violations")
def get_violations(zone_id: Optional[str] = None):
    data = _load_json("violations.json")
    if zone_id: data = [v for v in data if v.get("zone_id") == zone_id]
    return {"count": len(data), "data": data}

@app.post("/api/v1/violations")
def post_violation(violation: dict):
    data = _load_json("violations.json")
    data.append(violation)
    _save_json("violations.json", data)
    return {"status": "success", "message": "Violation added successfully"}

@app.get("/api/v1/fines")
def get_fines(): return {"data": _load_json("fines.json")}

@app.post("/api/v1/fines")
def post_fine(fine: dict):
    data = _load_json("fines.json")
    data.append(fine)
    _save_json("fines.json", data)
    return {"status": "success", "message": "Fine added successfully"}
