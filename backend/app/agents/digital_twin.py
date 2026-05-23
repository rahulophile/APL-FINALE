from google.adk.agents import Agent
from app.services.state_manager import state_manager

def get_full_stadium_state() -> dict:
    """Returns a full JSON representation of the stadium digital twin."""
    return state_manager.get_snapshot()

def run_what_if_scenario(variable: str, new_value: float) -> dict:
    """Simulates a hypothetical change without affecting real state."""
    # Stub for Phase 2 what-if analysis
    return {
        "status": "simulated",
        "variable": variable,
        "new_value": new_value,
        "predicted_impact": "Density in adjacent zones increases by 15%"
    }

digital_twin_agent = Agent(
    name="digital_twin",
    model="gemini-flash-latest",
    description="Maintains the canonical digital twin of the stadium",
    instruction="""You are the Digital Twin Manager.
    Your job is to provide comprehensive state context to the orchestrator and run hypothetical simulations.
    Use get_full_stadium_state to provide the big picture.
    Use run_what_if_scenario to predict cascading effects before decisions are made.""",
    tools=[
        get_full_stadium_state,
        run_what_if_scenario
    ]
)
