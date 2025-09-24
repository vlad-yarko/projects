from fastapi import FastAPI, Path
from fastapi.responses import JSONResponse
import uvicorn


app = FastAPI()

users = []


@app.post('/users/add/{username}')
async def add_user_hand(username = Path(..., example='mister business', description='username to add to list')):
    users.append(username)
    return JSONResponse(
        status_code=200,
        content={
            'message': 'Username was added'
        }
    )


@app.get('/users/get-all')
async def get_all_users_hand():
    if not users:
        return JSONResponse(
            status_code=403,
            content={
                'message': 'No users detected in list'
            }
        )
    return JSONResponse(
        status_code=200,
        content={
            'message': 'Good request',
            'users': users
        }
    )


if __name__ == '__main__':
    uvicorn.run('homework.task1:app', reload=True)
