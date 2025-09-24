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
    
    async def select_all():
        pass
    
    async def create_one(self, session: AsyncSession, **kwargs) -> int:
        stmt = insert(self.model).values(**kwargs).returning(self.model.id)
        id = await session.execute(stmt)
        await session.commit()
        return id
