from sqlalchemy import String, CheckConstraint, Integer
from sqlalchemy.orm import mapped_column, Mapped

from src.models.base import Base


class Participant(Base):
    __tablename__ = "participants"
    
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(50), unique=True)
    event: Mapped[str] = mapped_column(String(100), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    
    
    __table_args__ = (
        CheckConstraint('age >= 12 AND age <= 120', name='check_age_range'),
    )
