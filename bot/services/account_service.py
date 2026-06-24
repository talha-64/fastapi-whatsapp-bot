from sqlalchemy.orm import Session
from bot.models.user import User
from bot.models.account import Account

def get_user_by_phone(db: Session, phone: str):
    return db.query(User).filter(User.phone_number == phone).first()


def create_user(db: Session, phone: str, name: str, email: str = None):
    user = User(
        phone_number=phone,
        full_name=name,
        email=email
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_account_balance(db, user_id):
    account = (
        db.query(Account)
        .filter(Account.user_id == user_id)
        .first()
    )

    if not account:
        return 0

    return account.balance