from __future__ import annotations
import uuid
from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .room import Room
    from .equipment import Equipment

class RoomEquipment(Base):
    __tablename__ = "room_equipments"
    __table_args__ = (Index("ix_room_equipment_assignment", "re_room", "re_equipment", "re_assigned_at"),)

    re_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    re_room: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("rooms.room_id"), nullable=False)
    re_equipment: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("equipments.equipment_id"), nullable=False)
    re_assigned_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    re_unassigned_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    room: Mapped["Room"] = relationship(back_populates="room_equipments")
    equipment: Mapped["Equipment"] = relationship(back_populates="room_assignments")
