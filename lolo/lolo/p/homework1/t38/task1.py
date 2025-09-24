from pydantic import BaseModel, Field


class AnimalResponse(BaseModel):
    id: int
    name: str
    age: int = Field(ge=0)
    adopted: bool
