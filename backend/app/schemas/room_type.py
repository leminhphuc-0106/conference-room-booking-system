from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field


class RoomTypeBase(BaseModel):
    room_type_id: UUID
    room_type_name: str = Field(min_length=1, max_length=100)
    room_type_description: str | None = None
    room_type_capacity: int = Field(gt=0)


class RoomTypeCreate(RoomTypeBase):
    pass


class RoomTypeUpdate(BaseModel):
    room_type_name: str | None = Field(default=None, min_length=1, max_length=100)
    room_type_description: str | None = None
    room_type_capacity: int | None = Field(default=None, gt=0)


class RoomTypeResponse(RoomTypeBase):
    model_config = ConfigDict(from_attributes=True)
    
