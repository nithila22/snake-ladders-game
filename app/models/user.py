from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String, nullable=False)
    username = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    avatar_url = Column(String, nullable=True)
    is_admin = Column(Boolean, nullable=False, default=False)
    is_banned = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    total_games = Column(Integer, nullable=False, default=0)
    wins = Column(Integer, nullable=False, default=0)

    # Relationships to other tables
    game_sessions = relationship("GameSession", cascade="all, delete-orphan")
    game_participants = relationship("GameParticipant", cascade="all, delete-orphan")
    moves = relationship("Move", cascade="all, delete-orphan")
    leaderboard_entries = relationship("LeaderboardEntry", cascade="all, delete-orphan")