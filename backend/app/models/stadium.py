"""
Stadium Digital Twin Model
Generic 50,000 seat oval configuration.
"""

STADIUM_CONFIG = {
    "zones": {
        "zone_n": {"name": "North Stand", "capacity": 10000, "type": "seating", "covered": True, "coords": {"x": 150, "y": 50}, "adjacent_corridors": ["c_n_e", "c_n_w", "c_n_exit"]},
        "zone_s": {"name": "South Stand", "capacity": 10000, "type": "seating", "covered": True, "coords": {"x": 150, "y": 250}, "adjacent_corridors": ["c_s_e", "c_s_w", "c_s_exit"]},
        "zone_e": {"name": "East Stand", "capacity": 15000, "type": "seating", "covered": False, "coords": {"x": 250, "y": 150}, "adjacent_corridors": ["c_n_e", "c_s_e", "c_e_exit"]},
        "zone_w": {"name": "West Stand (VIP)", "capacity": 15000, "type": "seating", "covered": True, "coords": {"x": 50, "y": 150}, "adjacent_corridors": ["c_n_w", "c_s_w", "c_w_exit"]},
    },
    "corridors": {
        "c_n_e": {"name": "North-East Corridor", "width_m": 8, "length_m": 120, "connects": ["zone_n", "zone_e"], "max_flow": 800},
        "c_n_w": {"name": "North-West Corridor", "width_m": 8, "length_m": 120, "connects": ["zone_n", "zone_w"], "max_flow": 800},
        "c_s_e": {"name": "South-East Corridor", "width_m": 8, "length_m": 120, "connects": ["zone_s", "zone_e"], "max_flow": 800},
        "c_s_w": {"name": "South-West Corridor", "width_m": 8, "length_m": 120, "connects": ["zone_s", "zone_w"], "max_flow": 800},
        "c_n_exit": {"name": "North Exit Path", "width_m": 12, "length_m": 50, "connects": ["zone_n", "gate_n"], "max_flow": 1200},
        "c_s_exit": {"name": "South Exit Path", "width_m": 12, "length_m": 50, "connects": ["zone_s", "gate_s"], "max_flow": 1200},
        "c_e_exit": {"name": "East Exit Path", "width_m": 15, "length_m": 50, "connects": ["zone_e", "gate_e"], "max_flow": 1500},
        "c_w_exit": {"name": "West Exit Path", "width_m": 10, "length_m": 50, "connects": ["zone_w", "gate_w"], "max_flow": 1000},
    },
    "gates": {
        "gate_n": {"name": "Gate North", "location": "North", "max_throughput": 300, "adjacent_zone": "zone_n", "adjacent_corridor": "c_n_exit", "type": "entry_exit"},
        "gate_s": {"name": "Gate South", "location": "South", "max_throughput": 300, "adjacent_zone": "zone_s", "adjacent_corridor": "c_s_exit", "type": "entry_exit"},
        "gate_e": {"name": "Gate East (General)", "location": "East", "max_throughput": 500, "adjacent_zone": "zone_e", "adjacent_corridor": "c_e_exit", "type": "entry_exit"},
        "gate_w": {"name": "Gate West (VIP)", "location": "West", "max_throughput": 200, "adjacent_zone": "zone_w", "adjacent_corridor": "c_w_exit", "type": "entry_exit"},
    },
    "facilities": {
        "food_n": {"type": "food", "zone": "zone_n", "capacity": 100, "name": "North Food Court"},
        "food_e": {"type": "food", "zone": "zone_e", "capacity": 200, "name": "East Food Plazas"},
        "wash_n": {"type": "washroom", "zone": "zone_n", "capacity": 40, "name": "North WC"},
        "wash_e": {"type": "washroom", "zone": "zone_e", "capacity": 80, "name": "East WC"},
        "wash_s": {"type": "washroom", "zone": "zone_s", "capacity": 40, "name": "South WC"},
        "wash_w": {"type": "washroom", "zone": "zone_w", "capacity": 50, "name": "West WC"},
        "medical_n": {"type": "medical", "zone": "zone_n", "name": "Medical Center North"},
        "medical_s": {"type": "medical", "zone": "zone_s", "name": "Medical Center South"},
    },
    "parking": {
        "lot_vip": {"name": "VIP Parking", "capacity": 500, "nearest_gate": "gate_w"},
        "lot_gen_1": {"name": "General Parking East", "capacity": 3000, "nearest_gate": "gate_e"},
        "lot_gen_2": {"name": "General Parking North", "capacity": 1500, "nearest_gate": "gate_n"},
    },
    "emergency_exits": {
        "exit_n_e1": {"location": "NorthEast", "zone": "zone_e", "capacity": 500},
        "exit_s_e1": {"location": "SouthEast", "zone": "zone_e", "capacity": 500},
    }
}
