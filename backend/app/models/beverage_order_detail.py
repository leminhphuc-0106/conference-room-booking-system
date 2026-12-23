from __future__ import annotations
import uuid
from decimal import Decimal
from sqlalchemy import ForeignKey, Integer, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .beverage import Beverage
    from .beverage_order import BeverageOrder

class BeverageOrderDetail(Base):
    __tablename__ = "beverage_order_details"

    bod_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    bod_order: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("beverage_orders.beverage_order_id"), nullable=False)
    bod_beverage: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("beverages.beverage_id"), nullable=False)
    bod_quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    bod_unit_price: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    bod_total_price: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    order: Mapped["BeverageOrder"] = relationship(back_populates="details")
    beverage: Mapped["Beverage"] = relationship(back_populates="order_details")
