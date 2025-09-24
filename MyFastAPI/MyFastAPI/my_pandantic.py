from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import Optional


class UserSchema(BaseModel):
    name: str = Field(max_length=15, min_length=2)
    email: Optional[EmailStr] = None

    model_config = ConfigDict(extra='forbid')


class UserAgeSchema(UserSchema):
    age: int = Field(ge=0, le=99)


data = {"name": 'Vlad',
        'email': 'vladyarik88888@gmail.con',
        'age': 15}


user = UserSchema(**data)
user_age = UserAgeSchema(**data)

print(repr(user))
print(repr(user_age))