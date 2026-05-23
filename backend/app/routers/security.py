from fastapi import APIRouter
from pydantic import BaseModel
from app.services.state_manager import state_manager

router = APIRouter()

class IncidentRequest(BaseModel):
    description: str
    zone_id: str

@router.get("/status")
def get_security_status():
    return {"status": "GREEN", "active_incidents": []}

@router.post("/incident")
def report_incident(req: IncidentRequest):
    state_manager.log_agent_action("security_sentinel", "incident_reported", {"zone": req.zone_id, "desc": req.description})
    return {"status": "logged", "incident": req.description}
