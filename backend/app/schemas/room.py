from decimal import Decimal
from uuid import UUID
from app.schemas.room_type import RoomTypeResponse
from app.schemas.room_img import RoomImageResponse
from pydantic import BaseModel, ConfigDict, Field


class RoomBase(BaseModel):
    room_name: str = Field(min_length=1, max_length=100)
    room_type: UUID
    room_floor: UUID | None = None
    room_area: Decimal | None = Field(default=None, gt=0)
    room_description: str | None = None
    room_status: str = Field(min_length=1, max_length=30)


class RoomCreate(RoomBase):
    pass


class RoomUpdate(BaseModel):
    room_name: str | None = Field(default=None, min_length=1, max_length=100)
    room_type: UUID | None = None
    room_floor: UUID | None = None
    room_area: Decimal | None = Field(default=None, gt=0)
    room_description: str | None = None
    room_status: str | None = Field(default=None, min_length=1, max_length=30)


class RoomResponse(RoomBase):
    room_id: UUID

    room_type_detail: RoomTypeResponse
    images: list[RoomImageResponse] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)