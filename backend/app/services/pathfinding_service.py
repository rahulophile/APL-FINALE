import heapq
from pydantic import BaseModel
from typing import List, Optional
from app.models.stadium import STADIUM_CONFIG
from app.services.state_manager import state_manager

class NavigationRoute(BaseModel):
    path: List[str]
    estimated_minutes: int
    warnings: List[str]

class StadiumPathfinder:
    def __init__(self):
        self.graph = STADIUM_CONFIG["zones"]
        self.corridors = STADIUM_CONFIG["corridors"]

    def find_path(self, from_zone: str, to_zone: str, avoid_zones: List[str] = None) -> NavigationRoute:
        if avoid_zones is None: avoid_zones = []
        if from_zone == to_zone:
            return NavigationRoute(path=[from_zone], estimated_minutes=0, warnings=[])

        # Simple Dijkstra on zones connected by corridors
        # Weights modified by current zone density
        queue = [(0, from_zone, [])]
        visited = set()

        while queue:
            (cost, current, path) = heapq.heappop(queue)
            
            if current in visited:
                continue
                
            visited.add(current)
            path = path + [current]
            
            if current == to_zone:
                return NavigationRoute(
                    path=path,
                    estimated_minutes=int(cost / 10) + len(path), # dummy calc
                    warnings=["Route modified due to crowd density"] if avoid_zones else []
                )

            # Find connected zones
            for c_id in self.graph.get(current, {}).get("adjacent_corridors", []):
                corr = self.corridors.get(c_id)
                if not corr: continue
                # find the other end
                for next_zone in corr["connects"]:
                    if next_zone != current and next_zone not in visited:
                        if next_zone in avoid_zones:
                            continue
                        
                        # Calculate weight based on density
                        with state_manager._lock:
                            zone_stat = state_manager.zone_densities.get(next_zone, {})
                            density = zone_stat.get("current_count", 0) / (zone_stat.get("capacity", 1))
                        
                        weight = corr["length_m"] * (1.0 + (density * 2.0))
                        heapq.heappush(queue, (cost + weight, next_zone, path))

        return NavigationRoute(path=[], estimated_minutes=0, warnings=["No path found"])

pathfinder = StadiumPathfinder()
