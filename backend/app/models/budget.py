
import uuid

from datetime import date

from sqlalchemy import Numeric, Date, ForeignKey, CheckConstraint, UniqueConstraint, func

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

from decimal import Decimal

class Budget(Base):
    __tablename__ = "budgets"

    __table_args__ = (
        CheckConstraint(
            "monthly_limit > 0",
            name="budgets_monthly_limit_check"
        ),
        UniqueConstraint(
            "user_id",
            "month",
            name="budgets_user_id_month_key"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default=func.gen_random_uuid()
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    monthly_limit: Mapped[Decimal] = mapped_column(
    Numeric(12, 2),
    nullable=False
    )

    month: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    # Relationship
    user = relationship("User", back_populates="budgets")
