from typing import Union, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.utils.repository import SQLAlchemyRepository
from src.models.participant import Participant


class ParticipantRepository(SQLAlchemyRepository):
    model = Participant
    
    async def select_participants_by_event(self, event: str) -> Union[list, list[Participant]]:
        query = select(self.model).where(self.model.event == event)
        data = await self.session.execute(query)
        # if not data:
        #     data = []
        # else:
        data = data.scalars().all()
        return data
    
    async def select_participant_by_email(self, email: str) -> Optional[Participant]:
        query = select(self.model).where(self.model.email == email)
        data = await self.session.execute(query)
        data = data.scalar()
        return data
