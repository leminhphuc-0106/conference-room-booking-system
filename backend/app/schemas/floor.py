from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

class FloorBase(BaseModel):
    floor_name: str = Field(min_length=1, max_length=100)

class FloorCreate(FloorBase):
    pass

class FloorUpdate(BaseModel):
    floor_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

class FloorResponse(FloorBase):
    floor_id: UUID
    model_config = ConfigDict(from_attributes=True)