from __future__ import annotations
import uuid
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .room import Room

class RoomImage(Base):
    __tablename__ = "room_images"

    room_image_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    ri_room: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("rooms.room_id"), nullable=False)
    ri_url: Mapped[str] = mapped_column(Text, nullable=False)
    ri_is_primary: Mapped[bool] = mapped_column(Boolean, default=False)

    room: Mapped["Room"] = relationship(back_populates="images")
