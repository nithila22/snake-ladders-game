from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class GameCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    status: Optional[str] = Field(default=None, min_length=1)
    is_multiplayer: Optional[bool] = None
    invite_code: Optional[str] = Field(default=None, min_length=1)
    ai_difficulty: Optional[str] = Field(default=None, min_length=1)

class GameUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    status: Optional[str] = Field(default=None, min_length=1)
    is_multiplayer: Optional[bool] = None
    invite_code: Optional[str] = Field(default=None, min_length=1)
    ai_difficulty: Optional[str] = Field(default=None, min_length=1)

class GameResponse(BaseModel):
    id: int
    title: str
    description: str
    status: Optional[str] = None
    is_multiplayer: Optional[bool] = None
    invite_code: Optional[str] = None
    ai_difficulty: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
