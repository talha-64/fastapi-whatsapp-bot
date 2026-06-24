from sqlalchemy import Column, Integer, String, ForeignKey, Numeric
from bot.app.database.base import Base

class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    account_number = Column(String(30), unique=True)
    account_type = Column(String(20))  # savings/current
    balance = Column(Numeric(12, 2))
    status = Column(String(20))