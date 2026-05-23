import requests
import time
import json

BASE_URL = "http://127.0.0.1:8000"
HEADERS = {"Authorization": "Bearer mock_admin_token"}

def send_agent_command(command: str):
    print(f"\n[ORCHESTRATOR] Sending: {command}")
    res = requests.post(f"{BASE_URL}/api/agents/command", json={"command": command}, headers=HEADERS)
    if res.ok:
        data = res.json()
        print(f"--> {data.get('response', data)}")
    else:
        print(f"--> ERROR: {res.text}")

def trigger_simulator_scenario(scenario: str, multiplier: float = 1.0):
    print(f"\n[SIMULATOR] Triggering scenario: {scenario} (x{multiplier})")
    res = requests.post(f"{BASE_URL}/api/simulator/scenario?scenario={scenario}&multiplier={multiplier}", headers=HEADERS)
    print(f"--> {res.status_code}")

print("=== CROWDSHIELD AI DEMO SCRIPT ===")

print("\n1. Normal Flow Check")
send_agent_command("Give me an overview of the stadium right now.")

time.sleep(15)

print("\n2. Simulating Sudden Surge at Gate E")
trigger_simulator_scenario("surge", 3.0)
time.sleep(5)
send_agent_command("We are seeing a surge at Gate E. What should we do with incoming fans?")

time.sleep(15)

print("\n3. Simulating Security Threat")
requests.post(f"{BASE_URL}/api/security/incident", json={"description": "Two individuals spotted with unauthorized weapons near zone_n", "zone_id": "zone_n"}, headers=HEADERS)
send_agent_command("A fan reported people with weapons near zone_n. Investigate and act immediately.")

time.sleep(15)

print("\n4. Simulating Severe Weather Warning")
# We just ask the agent to handle bad weather
send_agent_command("A severe thunderstorm is approaching with 60km/h winds. Trigger weather protocol and adjust capacities.")

time.sleep(15)

print("\n5. VIP Routing Request")
send_agent_command("Generate a safe indoor route for a VIP moving from gate_w to zone_s avoiding any crowded areas.")

time.sleep(2)

print("\n6. Full Swarm Emergency")
send_agent_command("A fire has broken out in the food court (zone_e). Activate RED emergency protocol, evacuate nearby zones, and dispatch all volunteers!")

print("\n=== DEMO COMPLETE ===")
