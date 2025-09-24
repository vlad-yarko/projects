from pydantic import BaseModel, field_validator


class Lesson(BaseModel):
    title: str
    teacher_id: int
    subject: str
    pupils: str
