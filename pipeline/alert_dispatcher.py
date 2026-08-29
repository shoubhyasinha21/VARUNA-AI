import numpy as np

class AlertDispatcher:
    """Classifies risk tiers and formats alerts for disaster management agencies."""
    @staticmethod
    def evaluate_threat(cb_prob: float, ff_prob: float, ts_prob: float) -> dict:
        if cb_prob >= 0.75 or ff_prob >= 0.75:
            severity = "RED (CRITICAL ALERT)"
            action = "Immediate evacuation of vulnerable lower catchment zones."
        elif cb_prob >= 0.50 or ts_prob >= 0.60:
            severity = "ORANGE (HIGH WATCH)"
            action = "Pre-position NDRF/SDRF assets and alert district collectors."
        elif ts_prob >= 0.40:
            severity = "YELLOW (ADVISORY)"
            action = "Issue public weather warning; monitor live radar & satellite streams."
        else:
            severity = "GREEN (NORMAL)"
            action = "Routine operational monitoring."

        return {
            "severity": severity,
            "action_protocol": action,
            "max_probabilities": {
                "cloudburst": round(float(cb_prob), 3),
                "flash_flood": round(float(ff_prob), 3),
                "thunderstorm": round(float(ts_prob), 3)
            }
        }