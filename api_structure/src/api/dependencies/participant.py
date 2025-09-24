from typing import Annotated

from fastapi import Depends, HTTPException, Path, status

from src.api.dependencies.db import DBSession
from src.api.schemas.participant.participant import ParticipantIn, ParticipantPublic
from src.repositories.participant import ParticipantRepository
from src.services.participant import ParticipantService
        

async def participant_create(session: DBSession, data: ParticipantIn):
    service = ParticipantService(session, ParticipantRepository)
    participant = await service.get_participant(data.email)
    if participant:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Email must be unique"
        )
    id = await service.add_participant(
        name=data.name,
        email=data.email,
        age=data.age,
        event=data.event
    )
    return id
    


async def participant_event_get(session: DBSession, event: str = Path(examples=['dance'])):
    service = ParticipantService(session, ParticipantRepository)
    participants = await service.get_participants(event)
    return participants


participants = Annotated[list[ParticipantPublic], Depends(participant_event_get)]

participant_id = Annotated[ParticipantPublic, Depends(participant_create)]
