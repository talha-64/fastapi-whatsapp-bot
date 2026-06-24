from sqlalchemy.orm import Session
from bot.models.session import Session as UserSession


def get_session(db: Session, phone: str):
    return (
        db.query(UserSession)
        .filter(UserSession.phone_number == phone)
        .first()
    )


def create_session(db: Session, phone: str):
    session = UserSession(
        phone_number=phone,
        current_state="MAIN_MENU"
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return session


def update_session_state(db: Session, phone: str, state: str):
    session = get_session(db, phone)

    if session:
        session.current_state = state
        db.commit()
        return session

    return create_session(db, phone)