from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class LeaderboardEntry(Base):
    __tablename__ = "leaderboard_entry"
    __table_args__ = {"extend_existing": True}

    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True, nullable=False)
    win_rate = Column(Float, nullable=False)
    games_played = Column(Integer, nullable=False)
    wins = Column(Integer, nullable=False)

    user = relationship("User")
