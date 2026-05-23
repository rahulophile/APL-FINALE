from google.adk.agents import Agent
from app.services.state_manager import state_manager
from app.services.pathfinding_service import pathfinder

def activate_emergency_protocol(level: str, zones: list) -> dict:
    """Upgrades protocol GREEN -> YELLOW -> ORANGE -> RED."""
    valid_levels = ["GREEN", "YELLOW", "ORANGE", "RED"]
    if level not in valid_levels: return {"error": "invalid level"}
    
    with state_manager._lock:
        state_manager.emergency["protocol_level"] = level
        state_manager.emergency["active_zones"] = zones
        state_manager.log_agent_action("emergency_agent", "activate_protocol", {"level": level, "zones": zones})
    return {"status": "activated", "level": level}

def generate_evacuation_routes(zones: list) -> dict:
    """Graph-based optimal exit paths per zone."""
    routes = {}
    for z in zones:
        # Find nearest exit facility or gate
        route = pathfinder.find_path(z, "gate_n") # simplified
        routes[z] = route.model_dump()
    return routes

def notify_emergency_services(service_type: str) -> dict:
    state_manager.log_agent_action("emergency_agent", "notify_services", {"type": service_type})
    return {"status": "notified"}

def find_nearest_medical_station(zone_id: str) -> dict:
    route = pathfinder.find_path(zone_id, "medical_n") # simplified
    return {"medical_station": "medical_n", "eta_mins": route.estimated_minutes}

def broadcast_pa_announcement(message: str, zones: list) -> dict:
    state_manager.log_agent_action("emergency_agent", "broadcast_pa", {"message": message, "zones": zones})
    return {"status": "broadcasted"}

def get_emergency_status() -> dict:
    with state_manager._lock:
        return state_manager.emergency.copy()

emergency_agent = Agent(
    name="emergency",
    model="gemini-flash-latest",
    description="Manages safety protocols and evacuation routing",
    instruction="""You are the Emergency Response Commander.
    1. Activate protocols via activate_emergency_protocol based on orchestrator commands.
    2. Generate safe evacuation paths using generate_evacuation_routes.
    3. During ORANGE/RED, use broadcast_pa_announcement and notify_emergency_services.
    4. Provide find_nearest_medical_station for localized injuries.
    Never hesitate to elevate protocol if safety is compromised.""",
    tools=[
        activate_emergency_protocol,
        generate_evacuation_routes,
        notify_emergency_services,
        find_nearest_medical_station,
        broadcast_pa_announcement,
        get_emergency_status
    ]
)
