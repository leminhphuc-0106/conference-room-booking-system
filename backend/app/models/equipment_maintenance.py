from __future__ import annotations
import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .equipment import Equipment
    from .user import User

class EquipmentMaintenance(Base):
    __tablename__ = "equipment_maintenances"

    em_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    em_created_by: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id"))
    em_equipment: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("equipments.equipment_id"), nullable=False)
    em_reason: Mapped[str | None] = mapped_column(Text)
    em_description: Mapped[str | None] = mapped_column(Text)
    em_start_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    em_end_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    em_cost: Mapped[Decimal | None] = mapped_column(Numeric(15, 2))
    em_status: Mapped[str] = mapped_column(String(30), nullable=False)

    equipment: Mapped["Equipment"] = relationship(back_populates="maintenances")
    created_by: Mapped["User | None"] = relationship(back_populates="maintenances_created")
