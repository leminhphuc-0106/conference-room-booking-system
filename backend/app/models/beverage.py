from __future__ import annotations
import uuid
from decimal import Decimal
from sqlalchemy import ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .beverage_category import BeverageCategory
    from .beverage_order_detail import BeverageOrderDetail

class Beverage(Base):
    __tablename__ = "beverages"

    beverage_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    beverage_category: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("beverage_categories.category_id"), nullable=False)
    beverage_name: Mapped[str] = mapped_column(String(150), nullable=False)
    beverage_description: Mapped[str | None] = mapped_column(Text)
    beverage_price: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    beverage_image: Mapped[str | None] = mapped_column(Text)
    beverage_status: Mapped[str] = mapped_column(String(30), nullable=False)

    category: Mapped["BeverageCategory"] = relationship(back_populates="beverages")
    order_details: Mapped[list["BeverageOrderDetail"]] = relationship(back_populates="beverage")
