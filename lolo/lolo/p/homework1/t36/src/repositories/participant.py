from typing import Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.utils.repository import SQLAlchemyRepository
from src.models.participant import Participant


class ParticipantRepository(SQLAlchemyRepository):
    model = Participant
    
    async def select_participants_by_event(self, session: AsyncSession, event: str) -> Union[list, list[Participant]]:
        query = select(self.model).where(self.model.event == event)
        data = await session.execute(query)
        if not data:
            data = []
        return data
