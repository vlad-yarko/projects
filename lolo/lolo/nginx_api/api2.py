from fastapi import FastAPI
import uvicorn


app = FastAPI()


@app.get('/')
async def home_page():
    return {'message': 'API2'}


if __name__ == '__main__':
    uvicorn.run("api2:app", reload=True, port=8001)
