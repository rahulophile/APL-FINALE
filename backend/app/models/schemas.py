from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from .stadium import ZoneStatus, GateState
from datetime import datetime, timezone

def utc_now():
    return datetime.now(timezone.utc)

class ZoneDensity(BaseModel):
    zone_id: str
    current_count: int = Field(..., ge=0)
    capacity: int = Field(..., gt=0)
    status: ZoneStatus
    timestamp: datetime = Field(default_factory=utc_now)

class ThreatAssessment(BaseModel):
    threat_id: str
    severity: str # LOW, MODERATE, CRITICAL
    description: str
    zones_affected: List[str]
    timestamp: datetime = Field(default_factory=utc_now)

class EmergencyProtocol(BaseModel):
    level: str # GREEN, YELLOW, ORANGE, RED
    description: str
    active_evacuations: List[str] = []
    
class AgentActionLog(BaseModel):
    agent_name: str
    action_type: str
    input_data: Dict[str, Any]
    output_data: Dict[str, Any]
    user_id: str
    ip_address: str
    timestamp: datetime = Field(default_factory=utc_now)

class DashboardUpdate(BaseModel):
    zones: Dict[str, ZoneDensity]
    emergency_level: str
    recent_threats: List[ThreatAssessment]
    timestamp: datetime = Field(default_factory=utc_now)

class CommandRequest(BaseModel):
    command: str

class CommandResponse(BaseModel):
    response: str
    agents_consulted: List[str]
