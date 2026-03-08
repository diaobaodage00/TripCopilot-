from pydantic import BaseModel, Field
from typing import List


class TravelRequest(BaseModel):
    destination: str = Field(..., description="旅行目的地")
    days: int = Field(..., description="旅行天数")
    budget_rmb: int = Field(..., description="总预算，人民币")
    preferences: List[str] = Field(default_factory=list, description="用户偏好")
    constraints: List[str] = Field(default_factory=list, description="用户约束")