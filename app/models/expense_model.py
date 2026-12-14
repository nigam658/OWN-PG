
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Numeric,
)

from app.database import Base
from app.utils.time import now_ist


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)

    owner_id = Column(
        Integer,
        ForeignKey("owners.id"),
        nullable=False,
        index=True
    )

    building_id = Column(
        Integer,
        ForeignKey("buildings.id"),
        nullable=False,
        index=True
    )

    reason = Column(String(500), nullable=False)

    amount = Column(Numeric(10, 2), nullable=False)

    expense_date = Column(DateTime, default=now_ist, nullable=False)

    created_at = Column(DateTime, default=now_ist, nullable=False)

    updated_at = Column(
        DateTime,
        default=now_ist,
        onupdate=now_ist,
        nullable=False
    )
