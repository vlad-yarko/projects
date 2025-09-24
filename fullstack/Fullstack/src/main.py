from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routers import currency

origins = [
    'http://localhost:5174',
    'http://127.0.0.1:5174'
]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(currency.router)
