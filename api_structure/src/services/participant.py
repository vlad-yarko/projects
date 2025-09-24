from sqlalchemy.ext.asyncio import AsyncSession

from src.utils.service import Service
from src.utils.repository import Repository


class ParticipantService(Service):
    def __init__(self, session: AsyncSession, participant_repo: Repository):
        self.session = session
        self.participant_repo = participant_repo
        
    async def get_participants(
        self,
        event: str
    ):
        data = await self.participant_repo(self.session).select_participants_by_event(event)
        return data
        
    async def get_participant(
        self,
        email: str
    ):
        participant = await self.participant_repo(self.session).select_participant_by_email(email)
        return participant
    
    async def add_participant(
        self,
        name: str,
        email: str,
        age: int,
        event: str
    ) -> int:
        id = await self.participant_repo(self.session).create_one(
            name=name,
            email=email,
            age=age,
            event=event
        )
        return id
