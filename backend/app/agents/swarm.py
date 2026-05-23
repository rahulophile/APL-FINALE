from google.adk.agents import Agent
from app.services.state_manager import state_manager

def broadcast_to_all_agents(message: str) -> dict:
    """Triggers an all-hands alert across the ADK swarm."""
    state_manager.log_agent_action("swarm", "global_broadcast", {"message": message})
    return {"status": "broadcasted"}

def request_agent_consensus(decision: str) -> dict:
    """Asks all relevant agents to vote on a critical action."""
    # Stub: Swarm logic simulates consensus
    return {"consensus": "approved", "confidence": 0.95}

swarm_agent = Agent(
    name="swarm",
    model="gemini-flash-latest",
    description="Facilitates complex multi-agent negotiations and consensus",
    instruction="""You are the Swarm Communicator.
    When a highly complex issue arises (e.g. Weather requires capacity cut AND Security detects a threat),
    you facilitate communication across the agent network.
    Use broadcast_to_all_agents for urgent syncs.
    Use request_agent_consensus when the Orchestrator needs validation on a drastic measure (like stadium evacuation).""",
    tools=[
        broadcast_to_all_agents,
        request_agent_consensus
    ]
)
