from google.adk.agents import Agent
from app.services.pathfinding_service import pathfinder

def generate_indoor_path(start: str, destination: str, accessible_only: bool = False) -> dict:
    """Generates an indoor turn-by-turn navigation path."""
    route = pathfinder.find_path(start, destination)
    return {
        "path": route.path,
        "distance_m": route.total_distance,
        "eta_mins": route.estimated_minutes,
        "accessible": accessible_only
    }

def reroute_around_obstacle(current_path: list, obstacle_zone: str) -> dict:
    """Finds a detour when a route becomes blocked."""
    route = pathfinder.find_path(current_path[0], current_path[-1], avoid_zones=[obstacle_zone])
    return route.model_dump()

navigation_agent = Agent(
    name="navigation",
    model="gemini-flash-latest",
    description="Provides localized indoor navigation and rerouting for fans",
    instruction="""You are the Indoor Navigation Guide.
    You assist individual fans or groups with wayfinding.
    Use generate_indoor_path to find routes.
    If an incident occurs (reported by Security), use reroute_around_obstacle to provide safe detours.""",
    tools=[
        generate_indoor_path,
        reroute_around_obstacle
    ]
)
