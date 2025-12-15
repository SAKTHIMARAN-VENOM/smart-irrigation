# api.py
# Minimal FastAPI to issue control commands to ESP32 via polling.
# ESP32 can poll /cmd to get latest directive; a dashboard can POST to /cmd.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Command(BaseModel):
    action: str  # "pump_on" | "pump_off" | "auto"

latest_cmd = {"action": "auto", "ts": datetime.utcnow().isoformat()}

@app.post("/cmd")
def set_cmd(cmd: Command):
    global latest_cmd
    latest_cmd = {"action": cmd.action, "ts": datetime.utcnow().isoformat()}
    return {"ok": True, "latest": latest_cmd}

@app.get("/cmd")
def get_cmd():
    # ESP32 polls this endpoint
    return latest_cmd
