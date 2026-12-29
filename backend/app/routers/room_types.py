from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.database.dependencies import get_db
from app.controllers.room_type import RoomTypeController
from app.schemas import (
    APIResponse,
    RoomTypeResponse,
    RoomTypeCreate,
    RoomTypeUpdate
)

router = APIRouter(
    prefix="/room-types",
    tags=["Room Types"]
)


# GET: Lấy toàn bộ RoomType
@router.get(
    "/",
    response_model=APIResponse[list[RoomTypeResponse]]
)
def get_all_room_types(db: Session = Depends(get_db)):
    room_types = RoomTypeController.get_all_room_types(db)
    return APIResponse(
        status="success",
        message="Types of room retrieved successfully",
        data=room_types
    )


# GET: Lấy RoomType theo ID
@router.get(
    "/{room_type_id}",
    response_model=APIResponse[RoomTypeResponse]
)
def get_room_type_by_id(room_type_id: UUID, db: Session = Depends(get_db)):
    room_type = RoomTypeController.get_room_type_by_id(db, room_type_id)
    return APIResponse(
        status="success",
        message="Type of room retrieved successfully",
        data=room_type
    )


# POST: Tạo RoomType
@router.post(
    "/",
    response_model=APIResponse[RoomTypeResponse],
    status_code=status.HTTP_201_CREATED
)
def create_room_type(
    room_type_data: RoomTypeCreate,
    db: Session = Depends(get_db)
):
    room_type = RoomTypeController.create_room_type(db, room_type_data)
    return APIResponse(
        status="success",
        message="Room type created successfully",
        data=room_type
    )


# PUT: Cập nhật RoomType
@router.put(
    "/{room_type_id}",
    response_model=APIResponse[RoomTypeResponse]
)
def update_room_type(
    room_type_id: UUID,
    room_type_data: RoomTypeUpdate,
    db: Session = Depends(get_db)
):
    room_type = RoomTypeController.update_room_type(
        db, room_type_id, room_type_data
    )
    return APIResponse(
        status="success",
        message="Room type updated successfully",
        data=room_type
    )


# DELETE: Xóa RoomType
@router.delete(
    "/{room_type_id}",
    response_model=APIResponse[None]
)
def delete_room_type(room_type_id: UUID, db: Session = Depends(get_db)):
    RoomTypeController.delete_room_type(db, room_type_id)
    return APIResponse(
        status="success",
        message="Room type deleted successfully",
        data=None
    )