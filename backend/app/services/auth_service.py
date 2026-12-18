
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.user import User
from app.core.security import hash_password


class DuplicateEmailError(Exception):
    """Raised when an email is already registered."""


def register_user(
    db: Session,
    name: str,
    email: str,
    password: str
) -> User:
    # Normalize input
    name = name.strip()
    email = email.strip().lower()

    # Check whether the email already exists
    existing_user = db.scalar(
        select(User).where(User.email == email)
    )

    if existing_user:
        raise DuplicateEmailError("Email is already registered")

    # Hash the password before storing it
    hashed_password = hash_password(password)

    # Create the new user
    new_user = User(
        name=name,
        email=email,
        password_hash=hashed_password
    )

    db.add(new_user)

    try:
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        # Handle a duplicate-email race condition
        existing_user = db.scalar(
            select(User).where(User.email == email)
        )

        if existing_user:
            raise DuplicateEmailError(
                "Email is already registered"
            )

        raise

    return new_user
