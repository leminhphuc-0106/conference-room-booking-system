from __future__ import annotations
import uuid
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .role import Role
    from .permission import Permission

class RolePermission(Base):
    __tablename__ = "role_permissions"

    rp_role: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("roles.role_id"), primary_key=True)
    rp_permission: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("permissions.permission_id"), primary_key=True)

    role: Mapped["Role"] = relationship(back_populates="role_permissions")
    permission: Mapped["Permission"] = relationship(back_populates="role_permissions")
