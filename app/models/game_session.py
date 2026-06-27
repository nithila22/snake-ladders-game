from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base


class GameSession(Base):
    __tablename__ = "game_session"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    host_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    mode = Column(String, nullable=False)
    status = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    finished_at = Column(DateTime, nullable=True)
    board_config_id = Column(Integer, ForeignKey("board_config.id"), nullable=True)
    invite_code = Column(String, nullable=True)

    host = relationship("User" )
    board_config = relationship("BoardConfig" )
    participants = relationship("GameParticipant", cascade="all, delete-orphan")
    moves = relationship("Move", cascade="all, delete-orphan")