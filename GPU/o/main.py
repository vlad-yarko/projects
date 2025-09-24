from enum import Enum

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn


class StatusEnum(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"


# class Status(BaseModel):
#     username: str
#     status: StatusEnum


app = FastAPI()


@app.post('/status')
async def status_hand(status: StatusEnum):
    # return {
    #     'username': status.username,
    #     'status': status.status
    # }
    return {
        'status': status
    }


if __name__ == '__main__':
    uvicorn.run('o.main:app')
