from fastapi import FastAPI
import uvicorn


app = FastAPI()


@app.get('/{id}')
async def hand(id):
    return {
        'id': id
    }


if __name__ == '__main__':
    uvicorn.run(app)
