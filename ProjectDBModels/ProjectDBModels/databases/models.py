from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Text, String, Integer, Float, ForeignKey, CheckConstraint


class Base(DeclarativeBase):
    def __repr__(self):
        return f"{self.__class__.__name__}"


