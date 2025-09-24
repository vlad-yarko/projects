from pydantic import Field

from src.api.schemas.exception import ExceptionSchema


class ExceptionInvalidData(ExceptionSchema):
    detail: str = Field(examples=["Name mustn't contain numbers"])


# class ExceptionInvalidEvent(ExceptionSchema):
#     detail: str = Field(examples=["Name mustn't contain numbers"])

