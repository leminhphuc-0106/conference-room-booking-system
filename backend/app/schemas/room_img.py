from pydantic import BaseModel, ConfigDict
from uuid import UUID
class RoomImageBase(BaseModel):
    room_image_id: UUID
    ri_url: str
    ri_is_primary: bool


class RoomImageResponse(RoomImageBase):

    model_config = ConfigDict(from_attributes=True)