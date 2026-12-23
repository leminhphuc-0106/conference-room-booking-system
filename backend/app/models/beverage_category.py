from __future__ import annotations

from typing import TYPE_CHECKING
import uuid

from sqlalchemy import String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .beverage import Beverage

class BeverageCategory(Base):
    __tablename__ = "beverage_categories"

    category_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    category_name: Mapped[str] = mapped_column(String(100), nullable=False)
    category_description: Mapped[str | None] = mapped_column(Text)

    beverages: Mapped[list["Beverage"]] = relationship(back_populates="category")
