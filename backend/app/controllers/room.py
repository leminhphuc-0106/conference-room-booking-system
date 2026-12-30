from uuid import UUID
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.services.room import (
    RoomService,
    RoomNotFoundError,
    RoomTypeNotFoundError,
    FloorNotFoundError,
    InvalidRoomDataError,
    RoomNameDuplicateError
)

from app.schemas.room import RoomCreate, RoomUpdate


class RoomController:

    # Lấy toàn bộ Room
    @staticmethod
    def get_all_rooms(db: Session):
        return RoomService.get_all_rooms(db)

    # Lấy Room theo ID
    @staticmethod
    def get_room_by_id(db: Session, room_id: UUID):
        try:
            return RoomService.get_room_by_id(db, room_id)

        except RoomNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room not found"
            )

    # Tạo Room
    @staticmethod
    def create_room(db: Session, room_data: RoomCreate):
        try:
            return RoomService.create_room(db, room_data)

        except RoomTypeNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room type not found"
            )

        except FloorNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Floor not found"
            )

        except RoomNameDuplicateError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Room name already exists"
            )

    # Cập nhật Room
    @staticmethod
    def update_room(
        db: Session,
        room_id: UUID,
        room_data: RoomUpdate
    ):
        try:
            return RoomService.update_room(
                db, room_id, room_data
            )

        except RoomNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room not found"
            )

        except RoomTypeNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room type not found"
            )

        except FloorNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Floor not found"
            )

        except InvalidRoomDataError as e:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(e)
            )

        except RoomNameDuplicateError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Room name already exists"
            )

    # Xóa Room
    @staticmethod
    def delete_room(db: Session, room_id: UUID):
        try:
            return RoomService.delete_room(db, room_id)

        except RoomNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room not found"
            )