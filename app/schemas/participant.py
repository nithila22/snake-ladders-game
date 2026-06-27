from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ParticipantCreate(BaseModel):
    username: str = Field(min_length=1)
    game_id: int
    role: Optional[str] = None
    order: Optional[int] = None
    invite_code: Optional[str] = None


class ParticipantUpdate(BaseModel):
    role: Optional[str] = None
    order: Optional[int] = None


class ParticipantResponse(BaseModel):
    id: int
    username: str
    game_id: int
    role: Optional[str] = None
    order: Optional[int] = None
    invite_code: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
