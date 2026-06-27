from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Move(Base):
    __tablename__ = "move"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    game_session_id = Column(Integer, ForeignKey("game_session.id"), nullable=False)
    player_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    turn_number = Column(Integer, nullable=False)
    dice_value = Column(Integer, nullable=False)
    start_position = Column(Integer, nullable=False)
    end_position = Column(Integer, nullable=False)
    timestamp = Column(DateTime, server_default=func.now(), nullable=False)

    game_session = relationship("GameSession" )
    player = relationship("User" )