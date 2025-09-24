from fastapi import FastAPI
from src.routers import lesson
    
    
app = FastAPI()

app.include_router(lesson.router)

