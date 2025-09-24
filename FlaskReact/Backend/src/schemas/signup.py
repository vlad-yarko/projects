from pydantic import BaseModel, field_validator, Field, EmailStr
from pydantic_async_validation import async_field_validator, AsyncValidationModelMixin

from src.databases.engine import main_session
from src.databases.models import User


class SighUpSchema(AsyncValidationModelMixin, BaseModel):
    username: str = Field(...)
    email: EmailStr
    password: str = Field(...)

    @async_field_validator('username')
    async def check_username_and_email(self, value):
        if not value:
            raise ValueError('Username is required')
        if 2 <= len(value) <= 20:
            async with main_session() as session:
                u, e = await User.is_user(session, value, self.email)
            if u:
                return value
            raise ValueError(e)
        raise ValueError('Username must be about 2 and 20 characters')

    @field_validator('password')
    def check_password(cls, value):
        if not value:
            raise ValueError("Password is required")
        if 8 <= len(value) <= 25:
            return value
        raise ValueError("Password must be about 8 and 25 characters")
