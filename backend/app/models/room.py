from __future__ import annotations
import uuid
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .room_type import RoomType
    from .floor import Floor
    from .room_image import RoomImage
    from .booking import Booking
    from .room_equipment import RoomEquipment
    from .discount_room import DiscountRoom

class Room(Base):
    __tablename__ = "rooms"

    room_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    room_name: Mapped[str] = mapped_column(String(100), nullable=False)
    room_type: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("room_types.room_type_id"),
        nullable=False
    )
    room_floor: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("floors.floor_id")
    )
    room_area: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    room_description: Mapped[str | None] = mapped_column(Text)
    room_status: Mapped[str] = mapped_column(String(30), nullable=False)

    # Relationships
    room_type_detail: Mapped["RoomType"] = relationship(back_populates="rooms")
    floor: Mapped["Floor | None"] = relationship(back_populates="rooms")
    images: Mapped[list["RoomImage"]] = relationship(
        back_populates="room", cascade="all, delete-orphan"
    )
    bookings: Mapped[list["Booking"]] = relationship(back_populates="room")
    room_equipments: Mapped[list["RoomEquipment"]] = relationship(back_populates="room")
    discounts: Mapped[list["DiscountRoom"]] = relationship(
        back_populates="room", cascade="all, delete-orphan"
    )
