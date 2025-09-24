from enum import Enum

from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

car_data = {
    0: {
        "make": "Toyota",
        "model": "Camry",
        "year": 2020,
        "color": "White",
        "engine": "2.5L I4",
        "mileage": 15000
    },
    1: {
        "make": "BMW",
        "model": "X5",
        "year": 2022,
        "color": "Black",
        "engine": "3.0L I6",
        "mileage": 8000
    },
    2: {
        "make": "Tesla",
        "model": "Model 3",
        "year": 2021,
        "color": "Red",
        "engine": "Electric",
        "mileage": 12000
    }
}

class Color(Enum):
    RED = "red"
    WHITE = "white"
    BLACK = "black"

class Engine(Enum):
    ELECTRIC = "electric"
    PETROL = "petrol"

@app.get("/cars")
def index():
    return car_data

@app.get("/cars/{id_car}")
def index(id_car: int = Path(le=len(car_data))):
    return car_data[id_car]


class Cars(BaseModel):
    make: str = Field(min_length=2, pattern="^[A-Za-z0-9]+$", examples=["Ford"])
    model: str = Field(pattern="^[A-Za-z0-9]+$", examples=["Mustang"])
    year: int = Field(ge=1924, examples=[2000])
    color: Color = Field(Color.WHITE),
    engine: Engine = Field(Engine.PETROL),
    mileage: float = Field(ge=0, examples=[100])

@app.post("/cars/json", response_model=Cars)
def index2_2(
    car: Cars
):
    car_id = len(car_data)

    car_data[car_id] = {
        "make": car.make,
        "model": car.model,
        "year": car.year,
        "color": car.color,
        "engine": car.engine,
        "mileage": car.mileage
    }

    result = car.dict()

    return "Vasa"

@app.post("/cars")
def index2(
        make: str = Query(min_length=2, regex="^[A-Za-z0-9]+$", example="Ford"),
        model: str = Query(regex="^[A-Za-z0-9]+$", example="Mustang"),
        year: int = Query(ge=1924, example=2000),
        color: Color = Query(default=Color.WHITE),
        engine: Engine = Query(default=Engine.PETROL),
        mileage: float = Query(ge=0, example=100)

):
    car_id = len(car_data)

    car_data[car_id] = {
        "make": make,
        "model": model,
        "year": year,
        "color": color,
        "engine": engine,
        "mileage": mileage
    }
    return car_data[car_id]

@app.put("/cars/{id_car}")
def index3(id_car: int):
    return "Update all info about car "

@app.patch("/cars/{id_car}")
def index4(id_car: int):
    return "Update part of car"

@app.delete("/cars/{id_car}")
def index5(id_car: int):
    if id_car not in car_data.keys():
        return HTTPException(status_code=404, detail=f"Not found car with id {id_car}")
    del car_data[id_car]
    return "Deleted successfully"

@app.head("/cars")
def index6():
    return "All title and url for cars"


