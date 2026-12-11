
import uuid

from sqlalchemy import (
    String,
    ForeignKey,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class UserPreference(Base):
    __tablename__ = "user_preferences"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            name="user_preferences_user_id_key"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()")
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    language: Mapped[str | None] = mapped_column(
    String(20),
    server_default="en",
    nullable=True
    )

    timezone: Mapped[str | None] = mapped_column(
    String(60),
    server_default="Asia/Kolkata",
    nullable=True
    )

    preferences: Mapped[dict | None] = mapped_column(
        JSONB,
        server_default=text("'{}'::jsonb"),
        nullable=True
    )

    # Relationship
    user = relationship("User", back_populates="preferences")
