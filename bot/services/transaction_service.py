from sqlalchemy.orm import Session
from bot.models.transaction import Transaction


def get_last_transactions(db: Session, account_id: int, limit: int = 5):
    return (
        db.query( 
            Transaction.amount,
            Transaction.description,
            Transaction.transaction_type,
            Transaction.transaction_date
            )
        .filter(Transaction.account_id == account_id)
        .order_by(Transaction.transaction_date.desc())
        .limit(limit)
        .all()
    )