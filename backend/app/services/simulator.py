import asyncio
import random
from datetime import datetime, timezone
from app.services.state_manager import state_manager
from app.models.stadium import STADIUM_CONFIG

class CrowdSimulator:
    def __init__(self):
        self.running = False
        self.scenario = "normal"
        self.multiplier = 1.0
        self.task = None
        self.elapsed_seconds = 0

    def start(self):
        if not self.running:
            self.running = True
            self.task = asyncio.create_task(self._simulation_loop())

    def stop(self):
        self.running = False
        if self.task:
            self.task.cancel()

    def set_scenario(self, scenario: str, multiplier: float):
        self.scenario = scenario
        self.multiplier = multiplier

    async def _simulation_loop(self):
        while self.running:
            try:
                self.elapsed_seconds += 1
                
                # Simulate Gate Throughput adding to zones
                for gate_id, gate in STADIUM_CONFIG["gates"].items():
                    zone_id = gate["adjacent_zone"]
                    # Base rate (people per second)
                    rate = gate["max_throughput"] / 60.0 
                    
                    if self.scenario == "surge" and gate_id in ["gate_n", "gate_e"]:
                        rate *= 2.0  # massive surge on North/East
                    elif self.scenario == "evacuation":
                        rate = 0.0  # No new arrivals during evacuation
                    
                    actual_arrivals = int((rate * self.multiplier) + random.uniform(-1, 2))
                    if actual_arrivals < 0: actual_arrivals = 0
                    
                    if actual_arrivals > 0:
                        current = state_manager.zone_densities[zone_id]["current_count"]
                        state_manager.update_zone(zone_id, current + actual_arrivals)
                        
                        # Update gate stats
                        with state_manager._lock:
                            state_manager.gate_statuses[gate_id]["throughput"] = actual_arrivals * 60 # per min approx

                # Simulate internal movement (Diffusion)
                if self.elapsed_seconds % 5 == 0:
                    for zone_id, zone_data in state_manager.zone_densities.items():
                        # Random movement between zones via corridors could be implemented here
                        # For now, just a natural decay (people sitting down, leaving, etc)
                        current = zone_data["current_count"]
                        if current > 0:
                            if self.scenario == "evacuation":
                                # Rapid evacuation drain
                                decay = int(current * 0.15 * self.multiplier) + 5
                                state_manager.update_zone(zone_id, max(0, current - decay))
                            else:
                                # Normal diffusion/decay
                                decay = int(current * 0.01 * self.multiplier)
                                if decay > 0:
                                    state_manager.update_zone(zone_id, current - decay)
                                
            except Exception as e:
                print(f"Simulator Error: {e}")
            
            await asyncio.sleep(1.0)  # tick every second

simulator = CrowdSimulator()
