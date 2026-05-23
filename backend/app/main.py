import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.services.state_manager import state_manager
from app.services.simulator import simulator
from app.middleware.auth import FirebaseAuthMiddleware

from app.routers import agents, crowd, ticketing, security, simulator as sim_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Start the background simulator
    simulator.start()
    yield
    # Shutdown: Stop simulator
    simulator.stop()

app = FastAPI(title="CrowdShield AI", version="2.0", lifespan=lifespan)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Auth Middleware
app.add_middleware(FirebaseAuthMiddleware)

# Routers
app.include_router(agents.router, prefix="/api/agents", tags=["Agents"])
app.include_router(crowd.router, prefix="/api/crowd", tags=["Crowd"])
app.include_router(ticketing.router, prefix="/api/ticketing", tags=["Ticketing"])
app.include_router(security.router, prefix="/api/security", tags=["Security"])
app.include_router(sim_router.router, prefix="/api/simulator", tags=["Simulator"])

# WebSockets
active_dashboard_connections = []

@app.websocket("/ws/dashboard")
async def websocket_dashboard(websocket: WebSocket):
    await websocket.accept()
    active_dashboard_connections.append(websocket)
    try:
        while True:
            # Broadcast state every 2 seconds
            snapshot = state_manager.get_snapshot()
            await websocket.send_json(snapshot)
            await asyncio.sleep(2.0)
    except WebSocketDisconnect:
        active_dashboard_connections.remove(websocket)
    except Exception as e:
        print(f"WS Error: {e}")
        if websocket in active_dashboard_connections:
            active_dashboard_connections.remove(websocket)

@app.get("/")
def health_check():
    return {"status": "online", "version": "2.0"}
