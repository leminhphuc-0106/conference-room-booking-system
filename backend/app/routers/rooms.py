from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.database.dependencies import get_db
from app.controllers.room import RoomController

from app.schemas import (
    APIResponse,
    RoomResponse,
    RoomCreate,
    RoomUpdate
)

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)


# GET: Lấy toàn bộ Room
@router.get(
    "/",
    response_model=APIResponse[list[RoomResponse]]
)
def get_all_rooms(db: Session = Depends(get_db)):
    rooms = RoomController.get_all_rooms(db)

    return APIResponse(
        status="success",
        message="Rooms retrieved successfully",
        data=rooms
    )


# GET: Lấy Room theo ID
@router.get(
    "/{room_id}",
    response_model=APIResponse[RoomResponse]
)
def get_room_by_id(
    room_id: UUID,
    db: Session = Depends(get_db)
):
    room = RoomController.get_room_by_id(db, room_id)

    return APIResponse(
        status="success",
        message="Room retrieved successfully",
        data=room
    )


# POST: Tạo Room
@router.post(
    "/",
    response_model=APIResponse[RoomResponse],
    status_code=status.HTTP_201_CREATED
)
def create_room(
    room_data: RoomCreate,
    db: Session = Depends(get_db)
):
    room = RoomController.create_room(db, room_data)

    return APIResponse(
        status="success",
        message="Room created successfully",
        data=room
    )


# PUT: Cập nhật Room
@router.put(
    "/{room_id}",
    response_model=APIResponse[RoomResponse]
)
def update_room(
    room_id: UUID,
    room_data: RoomUpdate,
    db: Session = Depends(get_db)
):
    room = RoomController.update_room(
        db, room_id, room_data
    )

    return APIResponse(
        status="success",
        message="Room updated successfully",
        data=room
    )


# DELETE: Xóa Room
@router.delete(
    "/{room_id}",
    response_model=APIResponse[None]
)
def delete_room(
    room_id: UUID,
    db: Session = Depends(get_db)
):
    RoomController.delete_room(db, room_id)

    return APIResponse(
        status="success",
        message="Room deleted successfully",
        data=None
    )