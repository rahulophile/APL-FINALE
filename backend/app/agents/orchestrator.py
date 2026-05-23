from google.adk.agents import Agent
from app.services.state_manager import state_manager
import json

def get_stadium_overview() -> dict:
    """Pulls live summary data from shared state."""
    snapshot = state_manager.get_snapshot()
    return {
        "emergency_level": snapshot["emergency"]["protocol_level"],
        "weather_impact": snapshot["weather"]["impact_level"],
        "total_zones_active": len(snapshot["zones"]),
        "red_zones": sum(1 for z in snapshot["zones"].values() if z["status"] == "RED")
    }

def broadcast_dashboard_update(message: str) -> dict:
    """Pushes an important text update to the Dashboard Agent Feed."""
    state_manager.log_agent_action("orchestrator", "broadcast", {"message": message})
    return {"status": "broadcasted"}

def log_decision(context: str, decision: str) -> dict:
    state_manager.log_agent_action("orchestrator", "decision", {"context": context, "decision": decision})
    return {"status": "logged"}

# Note: Sub-agents are injected in routers/agents.py to avoid circular imports.
orchestrator_agent = Agent(
    name="orchestrator",
    model="gemini-flash-latest",
    description="Primary command agent that delegates tasks to specialized sub-agents",
    instruction="""You are the CrowdShield Command Orchestrator.
    You have a team of highly specialized sub-agents.
    When asked a complex question or presented with an incident:
    1. Assess the situation using get_stadium_overview.
    2. Delegate specific analysis to your sub-agents (e.g. ask crowd_flow for predictions, security_sentinel for threats).
    3. Synthesize their responses into a coherent action plan.
    4. Use log_decision to record why you chose this plan.
    5. ALWAYS provide a clear, conversational text response to the user explaining what you did and what you found. Do not just use tools and stop; you must talk back to the user.
    Do NOT try to guess specific zone details yourself—always ask your sub-agents!""",
    tools=[
        get_stadium_overview,
        broadcast_dashboard_update,
        log_decision
    ]
)
