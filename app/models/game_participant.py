from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class GameParticipant(Base):
    __tablename__ = "game_participant"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    game_session_id = Column(Integer, ForeignKey("game_session.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    player_order = Column(Integer, nullable=False)
    role = Column(String, nullable=False)

    game_session = relationship("GameSession")
    user = relationship("User")
