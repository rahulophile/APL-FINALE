from fastapi import APIRouter
from app.services.state_manager import state_manager

router = APIRouter()

@router.get("/density")
def get_stadium_density():
    with state_manager._lock:
        return state_manager.zone_densities.copy()

@router.post("/reroute")
def trigger_reroute(zone_id: str):
    # In a full flow, this would trigger the crowd_flow agent.
    # For now, we just simulate updating capacity/flow.
    with state_manager._lock:
        if zone_id in state_manager.zone_densities:
            state_manager.zone_densities[zone_id]["capacity"] += 1000
    state_manager.log_agent_action("crowd_flow", "manual_reroute", {"zone": zone_id})
    return {"status": "rerouted", "zone": zone_id}
