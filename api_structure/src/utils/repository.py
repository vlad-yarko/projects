from abc import ABC, abstractmethod

from sqlalchemy import insert
from sqlalchemy.ext.asyncio import AsyncSession


class Repository(ABC):
    @abstractmethod
    async def create_one():
        pass
    
    @abstractmethod
    async def select_all():
        pass
    
    
class SQLAlchemyRepository(Repository):
    model = None
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def select_all():
        pass
    
    async def create_one(self, **kwargs) -> int:
        stmt = insert(self.model).values(**kwargs).returning(self.model.id)
        id = await self.session.execute(stmt)
        await self.session.commit()
        return id.scalar()
