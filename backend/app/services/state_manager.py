import threading
from datetime import datetime, timezone
from pydantic import BaseModel
from typing import Dict, List, Optional
from app.models.stadium import STADIUM_CONFIG

class StadiumStateManager:
    """
    Singleton that holds all live state.
    """
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(StadiumStateManager, cls).__new__(cls)
                cls._instance._init_state()
            return cls._instance

    def _init_state(self):
        self.zone_densities = {}
        self.density_history = {}
        
        # Initialize zones
        for zone_id, config in STADIUM_CONFIG["zones"].items():
            self.zone_densities[zone_id] = {
                "zone_id": zone_id,
                "current_count": int(config["capacity"] * 0.1),  # start at 10%
                "capacity": config["capacity"],
                "status": "GREEN",
                "last_updated": datetime.now(timezone.utc).isoformat()
            }
            self.density_history[zone_id] = []

        self.gate_statuses = {}
        for gate_id, config in STADIUM_CONFIG["gates"].items():
            self.gate_statuses[gate_id] = {
                "gate_id": gate_id,
                "open": True,
                "throughput": 0,
                "max_throughput": config["max_throughput"],
                "status": "GREEN"
            }

        self.weather = {
            "temperature_c": 32,
            "condition": "Clear",
            "wind_kph": 10,
            "rain_probability": 0.05,
            "impact_level": "LOW"
        }
        
        self.emergency = {
            "protocol_level": "GREEN",
            "active_zones": [],
            "description": "Normal Operations"
        }
        
        self.predictions = {}
        self.volunteer_positions = {}
        self.facility_statuses = {}
        self.corridor_flows = {}
        self.active_swarm_alerts = []
        self.agent_actions = []

    def update_zone(self, zone_id: str, count: int):
        with self._lock:
            if zone_id in self.zone_densities:
                cap = self.zone_densities[zone_id]["capacity"]
                self.zone_densities[zone_id]["current_count"] = count
                self.zone_densities[zone_id]["last_updated"] = datetime.now(timezone.utc).isoformat()
                
                pct = count / cap if cap > 0 else 1.0
                status = "RED" if pct > 0.85 else "YELLOW" if pct > 0.70 else "GREEN"
                self.zone_densities[zone_id]["status"] = status
                
                # add to history
                self.density_history[zone_id].append((datetime.now(timezone.utc), count))
                # keep last 30 samples (assuming 1/min)
                if len(self.density_history[zone_id]) > 30:
                    self.density_history[zone_id].pop(0)

    def log_agent_action(self, agent_name: str, action: str, details: dict):
        with self._lock:
            self.agent_actions.append({
                "agent": agent_name,
                "action": action,
                "details": details,
                "timestamp": datetime.now(timezone.utc).isoformat()
            })
            if len(self.agent_actions) > 100:
                self.agent_actions.pop(0)

    def get_snapshot(self):
        with self._lock:
            return {
                "zones": self.zone_densities.copy(),
                "gates": self.gate_statuses.copy(),
                "weather": self.weather.copy(),
                "emergency": self.emergency.copy(),
                "predictions": self.predictions.copy(),
                "recent_actions": self.agent_actions[-5:]
            }

state_manager = StadiumStateManager()
