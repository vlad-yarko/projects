from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
import uvicorn


app = FastAPI()


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")


@app.post("/login")
async def login_hand(form_login: OAuth2PasswordRequestForm = Depends()):
    return "hello"


if __name__ == "__main__":
    uvicorn.run("jwt.main:app", reload=True, port=8000)
