from sqlalchemy import Column, Integer, Text

from app.database import Base


class BoardConfig(Base):
    __tablename__ = "board_config"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    config_json = Column(Text, nullable=False)
