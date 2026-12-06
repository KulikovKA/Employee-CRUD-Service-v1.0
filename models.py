from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    Integer, String, Numeric, DateTime,
    CheckConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    first_name: Mapped[str] = mapped_column(
        String, nullable=False
    )

    last_name: Mapped[str] = mapped_column(
        String, nullable=False
    )

    email: Mapped[str] = mapped_column(
        String, nullable=False, unique=True
    )

    position: Mapped[str] = mapped_column(
        String, nullable=False
    )

    department: Mapped[str] = mapped_column(
        String, nullable=False
    )

    salary: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "salary >= 0",
            name="check_salary_positive"
        ),
    )