import re
from datetime import datetime

from sqlalchemy import MetaData, Integer, func
from sqlalchemy.orm import (DeclarativeBase, Mapped, mapped_column,
                            declared_attr)
from sqlalchemy.ext.asyncio import AsyncAttrs



class Base(AsyncAttrs, DeclarativeBase):
    __abstract__=True

    metadata = MetaData()

    id: Mapped[int] = mapped_column(Integer, primary_key=True, 
                                    autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now()) 
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), 
                                                 onupdate=func.now())

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return re.sub(r'(?<!^)(?=[A-Z])', '_', cls.__name__).lower() + 's'