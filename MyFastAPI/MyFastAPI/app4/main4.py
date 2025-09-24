from fastapi import FastAPI, Request
import uvicorn
from app4.routers import account


app = FastAPI()
app.include_router(account.router)



@app.get('/')
async def home_page(request: Request):
    return {
        'message': 'Hello world',
    }


if __name__ == '__main__':
    print('http://127.0.0.1:8000/docs')
    uvicorn.run('app4.main4:app', reload=True)
