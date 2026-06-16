"""
SQLAlchemy models.

TODO: Define the Application model here.

Hint: needs to persist enough info to answer GET /applications/{id}, including
the original input, the decision (APPROVED / REJECTED) and the rejection
reasons when applicable.
"""

from app.database import Base  # noqa: F401
from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

# Your models here...
class CreditApplication(Base):
    __tablename__ = "credit_applications"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    amount: Mapped[int] = mapped_column(Integer, nullable=False)
    monthly_income: Mapped[int] = mapped_column(Integer, nullable=False)
    employment_months: Mapped[int] = mapped_column(Integer, nullable=False)
    external_score: Mapped[int] = mapped_column(Integer, nullable=False)
    product: Mapped[str] = mapped_column(String(20), nullable=False)
    
    decision: Mapped[str] = mapped_column(String(20), nullable=False)
    reasons: Mapped[str] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)