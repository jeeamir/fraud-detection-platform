from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth.schemas import UserCreate
from app.auth.models import User
from app.core.security import hash_password


class EmailAlreadyExists(Exception):
    pass


def register_user(db: Session, data: UserCreate) -> User:
    email = data.email.lower()

    existing_user = db.scalar(select(User).where(User.email == email))

    if existing_user:
        raise EmailAlreadyExists

    new_user = User(
        name=data.name,
        email=email,
        hashed_password=hash_password(data.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
