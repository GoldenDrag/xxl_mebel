from typing import Annotated

from fastapi import APIRouter, Depends

from ..logger import logger
from .schemas import (AllFurnituresSchema, FurnitureReadSchema,
                      OrderReadSchema, OrderWriteSchema, 
                      OrderSetRequestSchema, AllOrdersSchema)
from .service import (select_all_furnitures, select_furniture,
                      insert_order, select_all_orders,
                      select_all_furnitures_by_category)

router = APIRouter()


# @router.get("/furniture", response_model=AllFurnituresSchema)
# async def get_furnitures(
#     furnitures: Annotated[list[FurnitureReadSchema], 
#                           Depends(select_all_furnitures)]):
#     return AllFurnituresSchema(furnitures=furnitures)


@router.get("/furniture", response_model=AllFurnituresSchema)
async def get_furnitures_by_category(category: str | None = None):
    logger.info(f"All furnitures requested by category: {category}")
    if category is None: 
        furnitures = await select_all_furnitures()
    else:
        furnitures = await select_all_furnitures_by_category(category)
    
    return AllFurnituresSchema(furnitures=furnitures)


@router.get("/furniture/{id:int}", response_model=FurnitureReadSchema)
async def get_furniture(id:int):
    logger.info(f"Furnitures requested by id: {id}")
    return await select_furniture(id)


@router.post("/orders")
async def set_order(body:OrderSetRequestSchema):
    await insert_order(email=body.email, products=body.products)
    logger.info(f"New order added")


@router.get("/orders", response_model=AllOrdersSchema)
async def get_orders(email:str):
    logger.info(f"All orders requested by email: {email}")
    orders:list[OrderReadSchema] = await select_all_orders(email)
    return AllOrdersSchema(orders=orders)