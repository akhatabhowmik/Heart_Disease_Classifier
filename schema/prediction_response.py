from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    prediction: int = Field(..., description="The predicted class (0 or 1)")
    result: str = Field(..., description="Human-readable result (e.g., 'Heart Disease')")
    confidence: float = Field(..., description="Confidence score of the prediction")
