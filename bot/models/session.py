from sqlalchemy import Column, Integer, String, TIMESTAMP
from bot.app.database.base import Base
from datetime import datetime

class Session(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String(20), unique=True, index=True)

    current_state = Column(String(50), default="MAIN_MENU")
    last_menu = Column(String(50))

    updated_at = Column(TIMESTAMP, default=datetime.utcnow)