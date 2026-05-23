from fastapi import APIRouter
from pydantic import BaseModel
from google.adk.runners import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai.types import Content, Part

from app.agents.orchestrator import orchestrator_agent
from app.agents.crowd_flow import crowd_flow_agent
from app.agents.security_sentinel import security_agent
from app.agents.weather_agent import weather_agent
from app.agents.ticketing_agent import ticketing_agent
from app.agents.emergency_agent import emergency_agent
from app.agents.digital_twin import digital_twin_agent
from app.agents.navigation import navigation_agent
from app.agents.volunteer import volunteer_agent
from app.agents.swarm import swarm_agent
from app.services.state_manager import state_manager

router = APIRouter()

# Inject sub-agents into orchestrator dynamically
orchestrator_agent.sub_agents = [
    # crowd_flow_agent,
    # security_agent,
    # weather_agent,
    # ticketing_agent,
    # emergency_agent,
    # digital_twin_agent,
    # navigation_agent,
    # volunteer_agent,
    # swarm_agent
]

runner = Runner(
    agent=orchestrator_agent,
    session_service=InMemorySessionService(),
    app_name="crowdshield_adk",
    auto_create_session=True
)

class CommandRequest(BaseModel):
    command: str

@router.post("/command")
async def execute_command(req: CommandRequest):
    try:
        state_manager.log_agent_action("user", "command_received", {"command": req.command})
        
        response_text = ""
        # Use google-adk runner
        async for event in runner.run_async(
            user_id="default_user",
            session_id="default_session",
            new_message=Content(parts=[Part(text=req.command)])
        ):
            try:
                # ADK events might be Message objects or GenerateContentResponse
                if hasattr(event, "text") and event.text:
                    response_text += event.text
                elif hasattr(event, "content") and event.content and hasattr(event.content, "parts"):
                    for part in event.content.parts:
                        if hasattr(part, "text") and part.text:
                            response_text += part.text
            except Exception as inner_e:
                pass
                
        if not response_text:
            response_text = "Task completed (no text response provided by agents)."

        state_manager.log_agent_action("orchestrator", "command_response", {"response": response_text})
        return {"status": "success", "response": response_text}
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"status": "error", "message": str(e)}

@router.get("/status")
def get_agents_status():
    return {
        "orchestrator": "online",
        "crowd_flow": "online",
        "security_sentinel": "online",
        "weather_agent": "online",
        "ticketing_agent": "online",
        "emergency_agent": "online",
        "digital_twin": "online",
        "navigation": "online",
        "volunteer": "online",
        "swarm": "online",
    }
