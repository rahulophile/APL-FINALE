from fastapi import APIRouter
from pydantic import BaseModel
from app.services.state_manager import state_manager

router = APIRouter()

class TicketRequest(BaseModel):
    ticket_id: str

@router.get("/gates")
def get_gate_status():
    with state_manager._lock:
        return state_manager.gate_statuses.copy()

@router.post("/validate")
def validate_ticket(req: TicketRequest):
    return {"valid": True, "ticket_id": req.ticket_id}

@router.post("/reroute")
def reroute_ticket(req: TicketRequest):
    state_manager.log_agent_action("ticketing", "reroute_ticket", {"ticket": req.ticket_id})
    return {"status": "rerouted"}
