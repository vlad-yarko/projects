from sqlalchemy import String, Float, ForeignKey, insert, select, func
from sqlalchemy.orm import relationship, mapped_column, Mapped, DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

import asyncio


DB = 'postgresql+asyncpg://postgres:1234@localhost:5432/flask-project'

engine = create_async_engine(url=DB, echo=True)
session_fabric = async_sessionmaker(bind=engine, class_=AsyncSession)


class Base(DeclarativeBase):

    @classmethod
    async def create_tables(cls):
        async with engine.begin() as conn:
            await conn.run_sync(cls.metadata.create_all)


class Customer(Base):
    __tablename__ = 'customers'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    phone_number: Mapped[str] = mapped_column(String(15))

    orders: Mapped['Order'] = relationship('Order', back_populates='customer', uselist=True, lazy='joined')

    @classmethod
    async def add_new_customer(cls, name: str, phone_number: str) -> None:
        async with session_fabric() as session:
            await session.execute(insert(cls).values(
                name=name,
                phone_number=phone_number
            ))
            await session.commit()


class Order(Base):
    __tablename__ = 'orders'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    price: Mapped[float] = mapped_column(Float)
    customer_id: Mapped[int] = mapped_column(ForeignKey('customers.id'))

    customer: Mapped['Customer'] = relationship('Customer', back_populates='orders', uselist=False, lazy='joined')

    @classmethod
    async def create_order(cls, name: str, price: float, customer_id: int) -> None:
        async with session_fabric() as session:
            await session.execute(insert(cls).values(
                name=name,
                price=price,
                customer_id=customer_id
            ))
            await session.commit()

    @classmethod
    async def get_common_price_orders(cls) -> float:
        async with session_fabric() as session:
            data = await session.execute(select(func.sum(cls.price)))
            return data.scalar()


async def main():

    await Base.create_tables()

    await Customer.add_new_customer('Vlad', 'fkads;j')
    await Customer.add_new_customer('afjkdsl;', 'fdasf')
    await Customer.add_new_customer('afds;kladsn;;nl;', 'daf;ljk')

    await Order.create_order('faadsf', 0.1, 1)
    await Order.create_order('fadf', 0.1, 2)
    await Order.create_order('fafdsfas', 0.1, 2)
    await Order.create_order('faadfafdssf', 0.1, 1)

    return await Order.get_common_price_orders()


if __name__ == '__main__':
    data = asyncio.run(main())
    print(data)
