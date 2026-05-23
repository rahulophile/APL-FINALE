from google.adk.agents import Agent
from app.services.state_manager import state_manager

def get_volunteer_locations() -> dict:
    """Returns distribution of volunteers across zones."""
    return {"zone_n": 50, "zone_s": 50, "zone_e": 50, "zone_w": 50}

def dispatch_volunteers(target_zone: str, count: int, task: str) -> dict:
    """Sends volunteers to a zone to help with crowd control/info."""
    state_manager.log_agent_action("volunteer_agent", "dispatch", {"zone": target_zone, "count": count, "task": task})
    return {"status": "dispatched", "eta_mins": 5}

def send_volunteer_instructions(target_zone: str, instructions: str, language: str = "en") -> dict:
    """Pushes instructions to volunteer mobile apps."""
    state_manager.log_agent_action("volunteer_agent", "instructions", {"zone": target_zone, "msg": instructions, "lang": language})
    return {"status": "sent"}

volunteer_agent = Agent(
    name="volunteer",
    model="gemini-flash-latest",
    description="Manages volunteer distribution and assignments",
    instruction="""You are the Volunteer Copilot.
    You manage a workforce of 200 volunteers across the stadium.
    Use get_volunteer_locations to see coverage.
    If Crowd Flow predicts a bottleneck, proactively use dispatch_volunteers to send staff to form cordons or guide fans.
    Use send_volunteer_instructions to give them specific tasks in the correct language (EN/HI/Local).""",
    tools=[
        get_volunteer_locations,
        dispatch_volunteers,
        send_volunteer_instructions
    ]
)
