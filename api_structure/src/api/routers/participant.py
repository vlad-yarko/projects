from fastapi import APIRouter

from src.api.schemas.participant.participant import ParticipantPublic
from src.api.schemas.participant.exception import ExceptionInvalidData
from src.api.dependencies.participant import participants, participant_id


router = APIRouter(
    prefix='/participants',
    tags=['PARTICIPANT']
)


@router.get('/event/{event}',
            response_model=list[ParticipantPublic]
            )
async def participant_event_get_hand(parts: participants):
    return parts


@router.post("/",
            response_model=ParticipantPublic,
            responses={
                422: {'model': ExceptionInvalidData}
            }
            )
async def participant_create_post(participant: participant_id):
    return ParticipantPublic(id=participant)
