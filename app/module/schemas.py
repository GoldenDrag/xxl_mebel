from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

from ..schemas import BaseSchema



class FurnitureReadSchema(BaseSchema):
    id: int
    name: str
    price: int
    category: str
    created_at: datetime
    updated_at: datetime



class AllFurnituresSchema(BaseModel):
    furnitures: list[FurnitureReadSchema] = Field(
        default_factory=list()
    )



class OrderReadSchema(BaseSchema):
    id: int
    email: EmailStr
    products: list[FurnitureReadSchema] = Field(
        default_factory=list()
    )
    total_sum: int
    created_at: datetime
    updated_at: datetime



class OrderWriteSchema(BaseModel):
    email: EmailStr
    products: list[FurnitureReadSchema] = Field(
        default_factory=list()
    )
    total_sum: int



class OrderSetRequestSchema(BaseModel):
    email: EmailStr
    products: list[int]



class AllOrdersSchema(BaseModel):
    orders: list[OrderReadSchema] = Field(
        default_factory=list()
    )