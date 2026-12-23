from __future__ import annotations
import uuid
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import Date, ForeignKey, Numeric, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .equipment_type import EquipmentType
    from .room_equipment import RoomEquipment
    from .equipment_maintenance import EquipmentMaintenance

class Equipment(Base):
    __tablename__ = "equipments"

    equipment_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    equipment_type: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("equipment_types.equipment_type_id"), nullable=False)
    equipment_name: Mapped[str] = mapped_column(String(150), nullable=False)
    equipment_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    equipment_serial_number: Mapped[str | None] = mapped_column(String(100))
    equipment_purchase_price: Mapped[Decimal | None] = mapped_column(Numeric(15, 2))
    equipment_purchase_date: Mapped[date | None] = mapped_column(Date)
    equipment_warranty_end: Mapped[date | None] = mapped_column(Date)
    equipment_condition: Mapped[str | None] = mapped_column(String(30))
    equipment_status: Mapped[str | None] = mapped_column(String(30))

    equipment_type_rel: Mapped["EquipmentType"] = relationship(back_populates="equipments")
    room_assignments: Mapped[list["RoomEquipment"]] = relationship(back_populates="equipment")
    maintenances: Mapped[list["EquipmentMaintenance"]] = relationship(back_populates="equipment")
