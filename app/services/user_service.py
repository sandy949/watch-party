from sqlalchemy.orm import Session

from models.user import User
from schemas.user import UserCreate
from core.security import hash_password


def create_user(db: Session, user: UserCreate) -> User:
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise ValueError("A user with this email already exists.")

    db_user = User(email=user.email, password_hash=hash_password(user.password))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user