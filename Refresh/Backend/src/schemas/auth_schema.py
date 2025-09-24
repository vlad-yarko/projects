from pydantic import BaseModel
from pydantic_async_validation import AsyncValidationModelMixin, async_field_validator

from ..databases.models import User
from ..utils.utils import check_password


class SignUpSchema(AsyncValidationModelMixin, BaseModel):
    username: str
    password: str

    @async_field_validator('username')
    async def check_username(self, value):
        user = await User.is_user(value)
        if user:
            raise ValueError('Username is already taken')
        return value


class LogInSchema(AsyncValidationModelMixin, BaseModel):
    username: str
    password: str

    @async_field_validator('username')
    async def check_credentials(self, value):
        user = await User.is_user(value)
        if user:
            if check_password(self.password, user.password):
                return value
            raise ValueError('Incorrect password')
        raise ValueError('Username has not found')
