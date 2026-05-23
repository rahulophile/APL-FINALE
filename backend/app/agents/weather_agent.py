from google.adk.agents import Agent
from app.services.state_manager import state_manager
from app.models.stadium import STADIUM_CONFIG

def get_current_weather() -> dict:
    with state_manager._lock:
        return state_manager.weather.copy()

def assess_weather_safety_impact() -> dict:
    """Calculates impact of current weather on crowd safety."""
    weather = get_current_weather()
    impact = "LOW"
    recommendations = []
    
    if weather["rain_probability"] > 0.6 or weather["wind_kph"] > 40:
        impact = "HIGH"
        recommendations.append("Reduce uncovered zone capacities by 30%")
        recommendations.append("Reroute fans to covered corridors")
    elif weather["temperature_c"] > 38:
        impact = "MODERATE"
        recommendations.append("Deploy extra hydration stations in sunny zones")
        
    with state_manager._lock:
        state_manager.weather["impact_level"] = impact
        
    return {"impact": impact, "recommendations": recommendations}

def trigger_weather_protocol(condition: str) -> dict:
    """Triggers specific operations for severe weather."""
    state_manager.log_agent_action("weather_agent", "trigger_protocol", {"condition": condition})
    return {"status": "protocol_active", "condition": condition}

def get_weather_adjusted_capacities() -> dict:
    """Returns new capacities for zones based on cover status."""
    adjustments = {}
    weather = get_current_weather()
    if weather["impact_level"] == "HIGH" and weather["rain_probability"] > 0.5:
        for z_id, z_data in STADIUM_CONFIG["zones"].items():
            if not z_data["covered"]:
                adjustments[z_id] = int(z_data["capacity"] * 0.7) # 30% reduction
    return adjustments

weather_agent = Agent(
    name="weather_agent",
    model="gemini-flash-latest",
    description="Monitors weather impacts and triggers weather-adaptive operations",
    instruction="""You are the Weather Ops Manager.
    1. Monitor get_current_weather and assess_weather_safety_impact continually.
    2. If rain/wind impact is HIGH, trigger_weather_protocol.
    3. Calculate get_weather_adjusted_capacities and inform Crowd Flow agent to apply them.
    4. Protect fans from severe elements by proactively adjusting stadium operations.""",
    tools=[
        get_current_weather,
        assess_weather_safety_impact,
        trigger_weather_protocol,
        get_weather_adjusted_capacities
    ]
)
