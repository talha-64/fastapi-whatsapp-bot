from sqlalchemy import Column, Integer, ForeignKey, Numeric, String, TIMESTAMP
from bot.app.database.base import Base
from datetime import datetime

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))

    amount = Column(Numeric(12, 2))
    transaction_type = Column(String(20))  # credit/debit
    description = Column(String(255))

    transaction_date = Column(TIMESTAMP, default=datetime.utcnow)