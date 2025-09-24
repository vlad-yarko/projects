from fastapi import FastAPI, HTTPException, Path, status
from pydantic import BaseModel, Field, ValidationError
import uvicorn


class TaskResponse(BaseModel):
    id: int = Field(..., le=1000)


tasks = [
    {
        'id': 1
    },
    {
        'id': 2
    },
    {
        'id': 3
    }
]


app = FastAPI()


@app.get('/tasks/{task_id}', response_model=TaskResponse)
async def get_task_hand(task_id: int = Path(...)):
    try:
        response = TaskResponse(id=task_id)
    except ValidationError as e:
        # Antonyo take ne lubit
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    task = None
    for t in tasks:
        if t['id'] == task_id:
            task = 1
            break
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return response


if __name__ == "__main__":
    uvicorn.run("task3:app", port=8001)
