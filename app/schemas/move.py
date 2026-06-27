from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class MoveCreate(BaseModel):
    game_session_id: int
    player_id: int
    turn_number: int
    dice_value: int
    start_position: int
    end_position: int

    model_config = ConfigDict(from_attributes=True)


class MoveUpdate(BaseModel):
    game_session_id: Optional[int] = None
    player_id: Optional[int] = None
    turn_number: Optional[int] = None
    dice_value: Optional[int] = None
    start_position: Optional[int] = None
    end_position: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


class MoveResponse(BaseModel):
    id: int
    game_session_id: int
    player_id: int
    turn_number: int
    dice_value: int
    start_position: int
    end_position: int
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


class MoveRead(BaseModel):
    id: int
    game_session_id: int
    player_id: int
    turn_number: int
    dice_value: int
    start_position: int
    end_position: int
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
