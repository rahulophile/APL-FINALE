from fastapi import APIRouter, Query
from app.services.simulator import simulator

router = APIRouter()

@router.post("/scenario")
def trigger_scenario(scenario: str = Query(..., description="e.g. surge, evacuation"), multiplier: float = 1.0):
    simulator.set_scenario(scenario, multiplier)
    from app.services.state_manager import state_manager
    
    if scenario == "evacuation":
        with state_manager._lock:
            state_manager.emergency["protocol_level"] = "RED"
            state_manager.emergency["description"] = "Evacuation Initiated via Manual Override"
        # Call outside the lock to prevent deadlock since log_agent_action acquires it too
        state_manager.log_agent_action("orchestrator", "emergency_override", {"command": "INITIATE_EVACUATION", "status": "Executing rapid drain protocol"})
    elif scenario == "surge":
        state_manager.log_agent_action("orchestrator", "scenario_trigger", {"command": "SIMULATE_SURGE", "status": "Simulating massive gate surge"})
            
    return {"status": "scenario_started", "scenario": scenario, "multiplier": multiplier}

@router.get("/status")
def get_status():
    return {
        "running": simulator.running,
        "scenario": simulator.scenario,
        "multiplier": simulator.multiplier,
        "elapsed": simulator.elapsed_seconds
    }
