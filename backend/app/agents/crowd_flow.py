from google.adk.agents import Agent
from app.services.state_manager import state_manager
from app.services.prediction_engine import prediction_engine
from app.services.pathfinding_service import pathfinder

def get_zone_density(zone_id: str) -> dict:
    """Returns the current real-time density of a zone."""
    with state_manager._lock:
        data = state_manager.zone_densities.get(zone_id)
        if data:
            return {"zone_id": zone_id, "current": data["current_count"], "capacity": data["capacity"], "status": data["status"]}
        return {"error": "Zone not found"}

def predict_bottleneck(zone_id: str, minutes_ahead: int = 15) -> dict:
    """Predicts future crowd density 10-15 minutes into the future."""
    result = prediction_engine.predict(zone_id, minutes_ahead)
    return result.model_dump()

def generate_optimal_route(from_zone: str, to_zone: str) -> dict:
    """Finds safest walking path avoiding crowded areas."""
    # Find zones with RED status to avoid
    avoid = []
    with state_manager._lock:
        for z, data in state_manager.zone_densities.items():
            if data["status"] == "RED":
                avoid.append(z)
                
    route = pathfinder.find_path(from_zone, to_zone, avoid_zones=avoid)
    return route.model_dump()

def get_all_zones_density() -> dict:
    """Snapshot of all zones for heatmap rendering."""
    with state_manager._lock:
        return {z: {"pct": d["current_count"]/d["capacity"], "status": d["status"]} 
                for z, d in state_manager.zone_densities.items() if d["capacity"] > 0}

def update_zone_capacity(zone_id: str, new_capacity: int) -> dict:
    """Dynamic capacity adjustment for weather/emergency."""
    with state_manager._lock:
        if zone_id in state_manager.zone_densities:
            state_manager.zone_densities[zone_id]["capacity"] = new_capacity
            # recalculate status
            cnt = state_manager.zone_densities[zone_id]["current_count"]
            pct = cnt / new_capacity if new_capacity > 0 else 1.0
            state_manager.zone_densities[zone_id]["status"] = "RED" if pct > 0.85 else "YELLOW" if pct > 0.70 else "GREEN"
            return {"status": "success", "zone_id": zone_id, "new_capacity": new_capacity}
        return {"error": "zone not found"}

def get_historical_crowd_pattern(match_phase: str) -> dict:
    """Returns typical crowd patterns for match phases (pre_match, halftime, post_match)."""
    patterns = {
        "pre_match": {"trend": "rising", "peak_minutes_before_start": 15},
        "halftime": {"trend": "spiking", "food_zones": "high_density"},
        "post_match": {"trend": "falling", "exit_corridors": "critical"}
    }
    return patterns.get(match_phase, {"trend": "unknown"})

crowd_flow_agent = Agent(
    name="crowd_flow",
    model="gemini-flash-latest",
    description="Analyzes crowd movement, predicts bottlenecks, and manages safe routing",
    instruction="""You are the Crowd Flow Manager.
    1. Monitor zone densities via get_zone_density and get_all_zones_density.
    2. Run predict_bottleneck to foresee issues 15 mins out.
    3. If a bottleneck is predicted or detected, generate safe reroutes using generate_optimal_route.
    4. Adjust capacities if weather or emergencies dictate.
    Always be proactive, not just reactive.""",
    tools=[
        get_zone_density,
        predict_bottleneck,
        generate_optimal_route,
        get_all_zones_density,
        update_zone_capacity,
        get_historical_crowd_pattern
    ]
)
