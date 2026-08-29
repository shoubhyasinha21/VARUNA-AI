from pydantic import BaseModel
from typing import Dict, Optional, List

class AlertTriggerRequest(BaseModel):
    region_id: str
    latitude: float
    longitude: float
    lead_time_hours: int = 3
    local_language: str = "hi-IN" # Default to Hindi

class FeedbackRequest(BaseModel):
    rating: int
    comments: str
    region: str = "Unknown"

class NowcastResponse(BaseModel):
    status: str
    severity_level: str
    action_protocol: str
    lead_time: str
    max_risk_scores: Dict[str, float]
    explainable_ai: Dict[str, object]
    spatial_grid_dimensions: Dict[str, int]