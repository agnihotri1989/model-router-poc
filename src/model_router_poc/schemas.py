from typing import Literal
from pydantic import BaseModel, Field

ModelTier = Literal["fast", "reasoning"]

class RouteDecision(BaseModel):
    tier: ModelTier = Field(description="Query ko 'fast' ya 'reasoning' model par bhejna hai")
    confidence: float = Field(ge=0.0, le=1.0, description="Router ko apne decision par kitna bharosa hai")
    reason: str = Field(description="Ye model kyun chuna gaya")

class ModelResponse(BaseModel):
    query: str
    decision: RouteDecision
    model_name: str
    latency_sec: float
    cost_inr: float
    answer: str

