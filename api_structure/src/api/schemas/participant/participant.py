import re

from pydantic import BaseModel, Field, EmailStr, field_validator
from fastapi import HTTPException, status


class Participant(BaseModel):
    pass


class ParticipantPublic(Participant):
    id: int = Field(examples=[1])
    
    class Config:
        from_attributes = True


class ParticipantIn(Participant):
    name: str = Field(..., examples=['mister business'])
    email: EmailStr = Field(..., examples=['mister_business@gmail.com'])
    event: str = Field(..., examples=['dance'])
    age: int = Field(..., examples=[15], ge=12, le=120)
    

    @field_validator("name")
    def check_name(value):
        if re.search(r"[\d]+", value):
            # raise ValueError("Name mustn't contain numbers")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Name mustn't contain numbers"
            )
        return value
