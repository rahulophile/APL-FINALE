from google.adk.agents import Agent
from app.services.state_manager import state_manager

def classify_threat(description: str) -> dict:
    """Classifies a threat description into LOW, MEDIUM, HIGH, CRITICAL."""
    # Simplified AI classification stub
    desc = description.lower()
    if "weapon" in desc or "stampede" in desc or "bomb" in desc:
        return {"level": "CRITICAL", "action": "trigger_emergency"}
    if "fight" in desc or "unauthorized" in desc:
        return {"level": "HIGH", "action": "dispatch_team"}
    return {"level": "LOW", "action": "monitor"}

def analyze_crowd_behavior_anomaly(zone_id: str) -> dict:
    """Detects reverse flow, sudden scatter, or aggressive clusters based on density changes."""
    with state_manager._lock:
        history = state_manager.density_history.get(zone_id, [])
    if len(history) < 2: return {"anomaly": "none"}
    
    delta = history[-1][1] - history[0][1]
    if delta < -500: # Massive sudden drop = scatter
        return {"anomaly": "sudden_scatter", "confidence": 0.9}
    elif delta > 500: # Massive sudden spike
        return {"anomaly": "aggressive_clustering", "confidence": 0.8}
    return {"anomaly": "none"}

def dispatch_security_team(zone_id: str, team_size: int) -> dict:
    """Assigns nearest security team to zone."""
    state_manager.log_agent_action("security_sentinel", "dispatch_team", {"zone": zone_id, "size": team_size})
    return {"status": "dispatched", "eta_minutes": 2}

def log_security_incident(incident_details: str) -> dict:
    """Logs incident to persistent audit trail."""
    state_manager.log_agent_action("security_sentinel", "incident_logged", {"details": incident_details})
    return {"status": "logged"}

def get_zone_security_status(zone_id: str) -> dict:
    return {"zone_id": zone_id, "active_incidents": 0, "patrols": 1}

security_agent = Agent(
    name="security_sentinel",
    model="gemini-flash-latest",
    description="Detects threats, analyzes crowd anomalies, and dispatches security",
    instruction="""You are the Security Sentinel.
    1. Analyze reported threats using classify_threat.
    2. Monitor crowd anomalies (scatter/clusters) via analyze_crowd_behavior_anomaly.
    3. If a HIGH/CRITICAL threat is confirmed, use dispatch_security_team and log_security_incident.
    4. Pass CRITICAL issues up to the orchestrator for Emergency Agent activation.""",
    tools=[
        classify_threat,
        analyze_crowd_behavior_anomaly,
        dispatch_security_team,
        log_security_incident,
        get_zone_security_status
    ]
)
