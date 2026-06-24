from sqlalchemy import Column, Integer, String, TIMESTAMP
from bot.app.database.base import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String(20), unique=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100))
    cnic = Column(String(20))
    created_at = Column(TIMESTAMP, default=datetime.utcnow)