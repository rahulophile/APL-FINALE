from google.adk.agents import Agent
from app.services.state_manager import state_manager
from app.models.stadium import STADIUM_CONFIG

def get_all_gate_statuses() -> dict:
    with state_manager._lock:
        return state_manager.gate_statuses.copy()

def optimize_gate_allocation(ticket_id: str) -> dict:
    """AI-optimized gate recommendation based on live throughput."""
    gates = get_all_gate_statuses()
    best_gate = "gate_e"
    min_pct = 1.0
    for g_id, g_data in gates.items():
        if not g_data["open"]: continue
        pct = g_data["throughput"] / g_data["max_throughput"] if g_data["max_throughput"] > 0 else 1.0
        if pct < min_pct:
            min_pct = pct
            best_gate = g_id
    return {"recommended_gate": best_gate, "estimated_wait_mins": int(min_pct * 15)}

def validate_ticket(ticket_data: str) -> dict:
    return {"valid": True, "zone": "zone_n", "original_gate": "gate_n"}

def predict_arrival_surge(gate_id: str) -> dict:
    return {"surge_expected_in_mins": 20, "magnitude": "HIGH"}

def get_stadium_capacity() -> dict:
    with state_manager._lock:
        total_cap = sum(z["capacity"] for z in state_manager.zone_densities.values())
        total_curr = sum(z["current_count"] for z in state_manager.zone_densities.values())
        return {"current": total_curr, "max": total_cap, "pct": total_curr/total_cap if total_cap else 0}

def assign_entry_slot(ticket_id: str) -> dict:
    return {"ticket_id": ticket_id, "entry_slot": "18:00 - 18:15"}

def reroute_ticket_holder(ticket_id: str, new_gate: str) -> dict:
    state_manager.log_agent_action("ticketing_agent", "reroute_ticket", {"ticket": ticket_id, "new_gate": new_gate})
    return {"status": "rerouted", "new_gate": new_gate}

ticketing_agent = Agent(
    name="ticketing",
    model="gemini-flash-latest",
    description="Manages smart ticketing, gate allocation, and entry flows",
    instruction="""You are the Smart Ticketing Manager.
    1. Monitor get_all_gate_statuses to find queue imbalances.
    2. Use optimize_gate_allocation to find better entry points for incoming fans.
    3. If a gate is overloaded, use reroute_ticket_holder to balance the load.
    4. Provide assign_entry_slot to stagger arrivals and prevent predict_arrival_surge spikes.""",
    tools=[
        get_all_gate_statuses,
        optimize_gate_allocation,
        validate_ticket,
        predict_arrival_surge,
        get_stadium_capacity,
        assign_entry_slot,
        reroute_ticket_holder
    ]
)
