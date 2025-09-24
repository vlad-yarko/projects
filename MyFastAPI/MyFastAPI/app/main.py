from fastapi import FastAPI, HTTPException, Path, Query
import uvicorn
from typing import Optional
from pydantic import BaseModel, Field


app = FastAPI()


@app.get("/", summary='HOMIK', tags=['HOMICS'])
def home():
    return {'message': 'Hello world'}


people = {
    1: {
        "name": 'Vlad',
        "age": 15
    },
    2: {
        "name": "Oleg",
        "age": 25
    },
    3: {
        "name": 'Ruslan',
        "age": 50
    }
}


@app.get("/people")
def find_person_by_name(person_name: Optional[str] = Query(default=None,
                                                           description="Name of person")):
    if person_name is not None:
        for person in people:
            if people[person]['name'] == person_name:
                return people[person]
        return {'Data': 'Not found person'}
    else:
        return people


@app.get("/people/{people_id}")
def names_with_id(people_id: int = Path(...,
                                      title='id of person',
                                      description='id of person in people',
                                      ge=1,
                                      le=3,
                                      example=2)):
    for i in people.keys():
        if i == people_id:
            return people[people_id]
    raise HTTPException(status_code=404, detail='Not found id of name')


class PersonSchema(BaseModel):
    name: str = Field(min_length=2, max_length=25, examples=['name of person'])
    age: Optional[int] = Field(default=None, ge=0, le=99, examples=['age of person'])


@app.post("/add_person", summary="Add person to dict", tags=['People'])
def add_person(person: PersonSchema):
    current_id = len(people) + 1
    people[current_id] = dict()
    people[current_id]['name'] = person.name
    people[current_id]['age'] = person.age
    return {"Status": 'Success', "message": "Person was added successfully"}


@app.put("/update_person/{person_id}")
def update_person_hand(person: PersonSchema,person_id: int = Path(..., description='Id of person', title='ID')):
    if person_id in people:
        people[person_id]['name'] = person.name
        people[person_id]['age'] = person.age
        return {'status': 'okay', 'message': 'Person was updated successgully'}
    raise HTTPException(status_code=422, detail="No such id")


if __name__ == '__main__':
    uvicorn.run("app.main:app", reload=True)
