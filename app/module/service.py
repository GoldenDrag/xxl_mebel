from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Furniture, Order
from .schemas import FurnitureReadSchema, OrderReadSchema
from .unit_of_work import DatabaseUoW


async def select_all_furnitures():
    async with DatabaseUoW() as uow:
        session:AsyncSession = uow._session
        result = await session.scalars(select(Furniture))
        furnitures = result.all()
        return [FurnitureReadSchema.model_validate(f) for f in furnitures]


async def select_all_furnitures_by_category(category:str):
    async with DatabaseUoW() as uow:
        session:AsyncSession = uow._session
        result = await session.scalars(select(Furniture)
                                       .where(Furniture.category==category))
        furnitures = result.all()
        return [FurnitureReadSchema.model_validate(f) for f in furnitures]


async def select_furniture(id:int):
    async with DatabaseUoW() as uow:
        session:AsyncSession = uow._session
        result = await session.scalars(select(Furniture)
                                       .where(Furniture.id==id))
        furniture = result.one_or_none()
        
        if furniture is None: return 

        return FurnitureReadSchema.model_validate(furniture)
    

async def select_furniture_with_session(id:int, session:AsyncSession):
    result = await session.scalars(select(Furniture).where(Furniture.id==id))
    furniture = result.one_or_none()
        
    if furniture is None: return 

    return FurnitureReadSchema.model_validate(furniture)


async def insert_order(email, products:list[int]):
    async with DatabaseUoW() as uow:
        session:AsyncSession = uow._session
        
        try: 
            furnitures = []

            for id in products:
                furniture = await select_furniture_with_session(id, session) 
                furnitures.append({
                    "id": furniture.id,
                    "name": furniture.name,
                    "price": furniture.price,
                    "category": furniture.category,
                    "created_at": furniture.created_at.isoformat(),
                    "updated_at": furniture.updated_at.isoformat(),
                })

            total_sum = sum(furniture["price"] for furniture in furnitures)

            order = Order(email=email, products=furnitures, 
                              total_sum=total_sum)
            session.add(order)
        except Exception as e:
            await uow.rollback()
            raise
        await uow.commit()
    

async def select_all_orders(email:str):
    async with DatabaseUoW() as uow:
        session:AsyncSession = uow._session
        result = await session.scalars(select(Order).where(Order.email==email))
        orders = result.all()
        return [OrderReadSchema.model_validate(order) for order in orders]
