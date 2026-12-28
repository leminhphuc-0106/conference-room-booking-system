from __future__ import annotations
import uuid
from datetime import date, datetime
from typing import TYPE_CHECKING
from sqlalchemy import Date, DateTime, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

#Tránh import không cần thiết tại runtime
if TYPE_CHECKING:
    from .role import Role
    from .equipment_maintenance import EquipmentMaintenance
    from .booking import Booking

class User(Base):
    __tablename__ = "users"

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_lastname: Mapped[str | None] = mapped_column(String(100))
    user_firstname: Mapped[str | None] = mapped_column(String(100))
    user_birthday: Mapped[date | None] = mapped_column(Date)
    user_sex: Mapped[str | None] = mapped_column(String(10))
    user_role: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("roles.role_id"), nullable=False)
    user_numberphone: Mapped[str | None] = mapped_column(String(15), unique=True)
    user_email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    user_password: Mapped[str] = mapped_column(String(255), nullable=False)
    user_date_created: Mapped[datetime | None] = mapped_column(DateTime)
    user_date_updated: Mapped[datetime | None] = mapped_column(DateTime)
    user_status: Mapped[int] = mapped_column(Integer, default=1)

    role: Mapped["Role"] = relationship(back_populates="users")
    maintenances_created: Mapped[list["EquipmentMaintenance"]] = relationship(back_populates="created_by")
    bookings: Mapped[list["Booking"]] = relationship(back_populates="user")
