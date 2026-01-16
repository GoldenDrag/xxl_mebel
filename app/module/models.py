from sqlalchemy import MetaData, Integer, func, String
from sqlalchemy.orm import (DeclarativeBase, Mapped, mapped_column,
                            declared_attr)
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.dialects.postgresql import JSONB

from ..models import Base



class Furniture(Base):
    """
    Модель `Furniture` (мебель): 
    название, цена, категория (например, стол, стул, диван).
    """

    name: Mapped[str]
    price: Mapped[int]
    category: Mapped[str]



class Order(Base):
    """
    Модель `Order` (заказ): 
    email клиента, список товаров, общая сумма, дата создания.
    """
    email: Mapped[str]
    products: Mapped[list] = mapped_column(JSONB)
    total_sum: Mapped[int]

