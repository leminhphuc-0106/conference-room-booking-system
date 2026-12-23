from __future__ import annotations
import uuid
from typing import TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .room import Room

class Floor(Base):
    __tablename__ = "floors"

    floor_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    floor_name: Mapped[str] = mapped_column(String(100), nullable=False)

    rooms: Mapped[list["Room"]] = relationship(back_populates="floor")
