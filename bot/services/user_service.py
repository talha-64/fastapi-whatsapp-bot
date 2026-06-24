from sqlalchemy.orm import Session
from bot.models.user import User

# Get user by phone number
def get_user_by_phone(db: Session, phone: str):
    return db.query(User).filter(User.phone_number == phone).first()


# Create user (optional for future)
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