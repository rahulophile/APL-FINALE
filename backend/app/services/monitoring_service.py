from typing import Dict
from collections import defaultdict
import time

class MetricsRegistry:
    def __init__(self):
        self.counters = defaultdict(int)
        self.histograms = defaultdict(list)
        self.gauges = defaultdict(float)
        self.start_time = time.time()

    def inc_counter(self, name: str, labels: str = ""):
        self.counters[f"{name}{labels}"] += 1

    def observe(self, name: str, value: float, labels: str = ""):
        self.histograms[f"{name}{labels}"].append(value)
        if len(self.histograms[f"{name}{labels}"]) > 1000:
            self.histograms[f"{name}{labels}"].pop(0)

    def set_gauge(self, name: str, value: float, labels: str = ""):
        self.gauges[f"{name}{labels}"] = value

    def get_metrics(self) -> Dict:
        return {
            "uptime_seconds": time.time() - self.start_time,
            "counters": dict(self.counters),
            "gauges": dict(self.gauges),
            "histograms": {k: sum(v)/len(v) if v else 0 for k, v in self.histograms.items()}
        }

metrics = MetricsRegistry()
