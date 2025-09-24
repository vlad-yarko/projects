from abc import ABC, abstractmethod, ABCMeta
from typing import Any, TypeVar, List, Optional, Type, Dict, Union

from fastapi import HTTPException, status

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Integer, String, ForeignKey, PrimaryKeyConstraint, FLOAT, select, BigInteger, Boolean
from sqlalchemy.orm import relationship, mapped_column, Mapped
# from sqlalchemy.future import select

from sqlalchemy import func


T = TypeVar('T', bound='Base')


Base = declarative_base()


class MyBaseMeta(ABCMeta, type(Base)):
    pass


class AbstractBase(Base, ABC, metaclass=MyBaseMeta):
    __abstract__ = True

    id: Any

    @classmethod
    async def all(cls: Type[T], session: AsyncSession) -> List[T]:
        stmt = select(cls)
        result = await session.execute(stmt)
        return list(result.scalars())

    @classmethod
    async def get(cls: Type[T], session: AsyncSession, obj_id: Any) -> Optional[T]:
        result = await session.get(cls, obj_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{cls.__name__} with id {obj_id} not found"
            )
        return result

    @classmethod
    async def update(cls: Type[T], session: AsyncSession, obj_id: Any, **kwargs) -> Optional[T]:
        query = await session.get(cls, obj_id)
        if not query:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{cls.__name__} with id {obj_id} not found"
            )
        for key, value in kwargs.items():
            if hasattr(query, key):
                setattr(query, key, value)
        await session.commit()
        await session.refresh(query)
        return query

    @classmethod
    async def delete(cls: Type[T], session: AsyncSession, obj_id: Any) -> bool:
        query = await session.get(cls, obj_id)
        if not query:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{cls.__name__} with id {obj_id} not found"
            )
        await session.delete(query)
        await session.commit()
        return True

    @classmethod
    async def create(cls, session: AsyncSession, **kwargs):
        obj = cls(**kwargs)
        session.add(obj)
        await session.commit()
        return obj

    def to_dict(self) -> Dict[str, Any]:
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}

    @classmethod
    async def serialize(cls: Type[T], session: AsyncSession, obj_id: Optional[Any] = None) -> Union[List[Dict[str, Any]], Dict[str, Any]]:
        if obj_id is not None:
            instance = await cls.get(session, obj_id)
            return cls.to_dict(instance)
        else:
            instances = await cls.all(session)
            return [cls.to_dict(instance) for instance in instances]

    @classmethod
    async def get_by_title(cls, session: AsyncSession, value):
        data = await session.execute(select(cls, Category).join(Category, Category.id == cls.category_id).where(func.lower(cls.title).contains(value)))
        response = data.all()
        return response


class MyProduct(AbstractBase):
    __tablename__ = "my_products"

    product_id: Mapped[int] = mapped_column(Integer, index=True)

    brand: Mapped[str] = mapped_column(nullable=False)
    currency: Mapped[str] = mapped_column(nullable=False)
    channel_name: Mapped[str] = mapped_column(nullable=False, index=True)
    title: Mapped[str] = mapped_column(nullable=False)
    size: Mapped[str] = mapped_column(nullable=False, index=True)
    description: Mapped[str] = mapped_column(nullable=False)
    original_price: Mapped[float] = mapped_column(FLOAT, nullable=False)
    condition: Mapped[str] = mapped_column(nullable=False, index=True)
    url: Mapped[str] = mapped_column(nullable=False)
    discounted_price: Mapped[str] = mapped_column(nullable=False)
    discounted: Mapped[bool] = mapped_column(nullable=False)
    seller_contact: Mapped[str] = mapped_column(nullable=False)
    photo: Mapped[str] = mapped_column(nullable=False)
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey('categories.id'))

    category: Mapped["Category"] = relationship('Category', back_populates='products')

    __table_args__ = (
        PrimaryKeyConstraint('product_id', name='Unique_my_product'),
    )


class Category(AbstractBase):
    __tablename__ = 'categories'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)

    products = relationship('MyProduct', back_populates='category')


class User(AbstractBase):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tg_id: Mapped[int] = mapped_column(BigInteger, nullable=False)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False)

    @classmethod
    async def get_by_tg_id(cls, session: AsyncSession, value: int):
        response = await session.execute(select(cls).where(cls.tg_id == value))
        return response.scalar()


CLASS_MAP: Dict[str, Type[AbstractBase]] = {
    "my_products": MyProduct,
    "categories": Category
}

# async def add_category_and_product(session: AsyncSession):
#
#     category = await Category.create(
#         session,
#         id=3,
#         name="Test category"
#     )
#     print("Category Created:", category.to_dict())
#
#
#     product = await MyProduct.create(
#         session,
#         product_id=1,
#         source="Online",
#         title="Smartphone",
#         size="Standard",
#         description="Latest model smartphone with advanced features",
#         price="699",
#         state="New",
#         available="In Stock",
#         image="smartphone_image_url",
#         category_id=category.id
#     )
#     print("Product Created:", product.to_dict())
#
#     # Serialize all products
#     all_products = await MyProduct.serialize(session)
#     print("All Products:", all_products)
#
#     # Serialize one product
#     one_product = await MyProduct.serialize(session, obj_id=1)
#     print("Single Product:", one_product)
#
# async def main():
#     from src.telegram.api_dir.databases.engine import main_session
#     async with main_session() as session:
#         await add_category_and_product(session)
#
#
# asyncio.run(main())
