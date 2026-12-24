# schemas/role.py

from pydantic import BaseModel, ConfigDict
from uuid import UUID

class RoleCreate(BaseModel):
    role_name: str
    role_description: str | None = None


class RoleUpdate(BaseModel):
    role_name: str | None = None
    role_description: str | None = None


class RoleResponse(BaseModel):
    role_id: UUID
    role_name: str
    role_description: str | None

    model_config = ConfigDict(from_attributes=True)