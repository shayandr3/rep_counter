from pydantic import BaseModel
from typing import List, Optional


class SessionResponse(BaseModel):
    message: str
    session_active: bool


class StatsResponse(BaseModel):
    rep_count: int
    feedback: str
    form_correct: Optional[bool]
    errors: List[str]
    angle: Optional[float]


class ResetResponse(BaseModel):
    message: str
    rep_count: int