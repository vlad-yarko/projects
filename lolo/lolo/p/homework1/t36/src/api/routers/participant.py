from fastapi import APIRouter

from src.api.dependencies.participant import 


router = APIRouter(
    prefix='/participants',
    tags=['PARTICIPANT']
)


@router.get('/event/{event_name}')
async def participant_event_get_hand():
    



@router.post("/")
async def participant_create_post():
    pass
