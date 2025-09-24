from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)
    
    
class Animal(Base):
    __tablename__ = "animals"
    
    health_status: Mapped[str] = mapped_column(String(100))
