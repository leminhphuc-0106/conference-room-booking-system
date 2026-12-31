from __future__ import annotations
import uuid
from typing import TYPE_CHECKING
from sqlalchemy import Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .room import Room
    from .room_price import RoomPrice

class RoomType(Base):
    __tablename__ = "room_types"

    room_type_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    room_type_name: Mapped[str] = mapped_column(String(100), nullable=False)
    room_type_description: Mapped[str | None] = mapped_column(Text)
    room_type_capacity: Mapped[int] = mapped_column(Integer, nullable=False)

    rooms: Mapped[list["Room"]] = relationship(back_populates="room_type_detail")
    prices: Mapped[list["RoomPrice"]] = relationship(back_populates="room_type")
