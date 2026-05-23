from datetime import datetime, timezone
from pydantic import BaseModel
from typing import Dict, List
from app.services.state_manager import state_manager

class PredictionResult(BaseModel):
    zone_id: str
    predicted_density: float
    predicted_count: int
    confidence_score: float
    trend: str
    bottleneck_risk: bool

class CrowdPredictionEngine:
    """
    Predicts crowd density 10-15 minutes into the future using exponential smoothing.
    """
    def __init__(self):
        self.alpha = 0.3  # smoothing factor

    def predict(self, zone_id: str, minutes_ahead: int = 15) -> PredictionResult:
        with state_manager._lock:
            history = state_manager.density_history.get(zone_id, [])
            cap = state_manager.zone_densities[zone_id]["capacity"]
            current_count = state_manager.zone_densities[zone_id]["current_count"]

        if not history or len(history) < 2:
            # Not enough data, just return current
            return PredictionResult(
                zone_id=zone_id,
                predicted_density=(current_count / cap) if cap > 0 else 0.0,
                predicted_count=current_count,
                confidence_score=0.1,
                trend="stable",
                bottleneck_risk=False
            )

        # Simple Exponential Smoothing
        smoothed = history[0][1]
        for _, val in history[1:]:
            smoothed = self.alpha * val + (1 - self.alpha) * smoothed
        
        # Calculate recent trend (rate of change per minute approx)
        recent_delta = history[-1][1] - history[0][1]
        time_diff = (history[-1][0] - history[0][0]).total_seconds() / 60.0
        rate_per_min = recent_delta / time_diff if time_diff > 0 else 0

        predicted_count = int(smoothed + (rate_per_min * minutes_ahead))
        if predicted_count < 0: predicted_count = 0
        if predicted_count > cap * 1.5: predicted_count = int(cap * 1.5)

        trend = "stable"
        if rate_per_min > 5: trend = "rising"
        elif rate_per_min < -5: trend = "falling"

        predicted_density = predicted_count / cap if cap > 0 else 0.0
        
        return PredictionResult(
            zone_id=zone_id,
            predicted_density=predicted_density,
            predicted_count=predicted_count,
            confidence_score=0.85 if len(history) > 10 else 0.4,
            trend=trend,
            bottleneck_risk=predicted_density > 0.85
        )

prediction_engine = CrowdPredictionEngine()
