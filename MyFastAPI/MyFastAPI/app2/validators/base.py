from pydantic import BaseModel, Field, EmailStr, field_validator, validator, ConfigDict
from typing import Annotated


class UserSchema(BaseModel):
    name: str
    email: EmailStr

    @field_validator('name')
    def check_name(cls, value):
        if 2 <= len(value) <= 30:
            return value
        else:
            raise ValueError('Name must be between 2 and 30 characters')


class UserLoginSchema(BaseModel):
    username: Annotated[str, Field(..., min_length=2, max_length=30)]
    password: Annotated[str, Field(..., min_length=8, max_length=30)]

    model_config = ConfigDict(extra='forbid',
                              json_schema_extra={
                                "example": {
                                    "username": "Username of your account that you have registered",
                                    "password": "Password of your account that you have registered"
                                }
                            })
