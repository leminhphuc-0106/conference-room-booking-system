from __future__ import annotations
import uuid
from typing import TYPE_CHECKING
from sqlalchemy import String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .equipment import Equipment

class EquipmentType(Base):
    __tablename__ = "equipment_types"

    equipment_type_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    equipment_type_name: Mapped[str] = mapped_column(String(100), nullable=False)
    equipment_type_description: Mapped[str | None] = mapped_column(Text)

    equipments: Mapped[list["Equipment"]] = relationship(back_populates="equipment_type_rel")
