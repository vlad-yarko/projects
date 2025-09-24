from contextlib import asynccontextmanager

from fastapi import FastAPI


from db import sessionmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    sessionmanager.connect_to_db()
    yield
    await sessionmanager.close()
    
    
app = FastAPI(lifespan=lifespan)

