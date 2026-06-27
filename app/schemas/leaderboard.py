from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class LeaderboardCreate(BaseModel):
    user_id: int
    username: str = Field(min_length=1)
    wins: int = Field(ge=0)
    losses: int = Field(ge=0)
    rank: Optional[int] = None


class LeaderboardUpdate(BaseModel):
    username: Optional[str] = Field(default=None, min_length=1)
    wins: Optional[int] = Field(default=None, ge=0)
    losses: Optional[int] = Field(default=None, ge=0)
    rank: Optional[int] = None


class LeaderboardResponse(BaseModel):
    id: int
    user_id: int
    username: str
    wins: int
    losses: int
    win_rate: float
    rank: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


# Alias for read schema used elsewhere in the project
class LeaderboardRead(LeaderboardResponse):
    pass
