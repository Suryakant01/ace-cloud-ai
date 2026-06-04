import json
import os

DB_FILE = "jobs_db.json"

def _load_db():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r") as f:
        return json.load(f)

def _save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def create_job(job_id: str):
    db = _load_db()
    db[job_id] = {"status": "Processing...", "summary": None}
    _save_db(db)

def update_job(job_id: str, summary: str):
    db = _load_db()
    db[job_id] = {"status": "Completed", "summary": summary}
    _save_db(db)

def get_job(job_id: str):
    return _load_db().get(job_id, {"error": "Job not found"})