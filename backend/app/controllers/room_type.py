
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from uuid import UUID

from app.services.room_type import (
    RoomTypeService,
    DuplicateRoomTypeNameError
)

from app.schemas.room_type import RoomTypeCreate, RoomTypeUpdate


class RoomTypeController:

    # Lấy toàn bộ RoomType
    @staticmethod
    def get_all_room_types(db: Session):
        return RoomTypeService.get_all_room_types(db)

    # Lấy RoomType theo ID
    @staticmethod
    def get_room_type_by_id(db: Session, room_type_id: UUID):
        room_type = RoomTypeService.get_room_type_by_id(
            db, room_type_id
        )

        if room_type is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room type not found"
            )

        return room_type

    # Tạo RoomType
    @staticmethod
    def create_room_type(db: Session, room_type_data: RoomTypeCreate):
        try:
            return RoomTypeService.create_room_type(
                db, room_type_data
            )

        except DuplicateRoomTypeNameError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Room type name already exists"
            )

    # Cập nhật RoomType
    @staticmethod
    def update_room_type(
        db: Session,
        room_type_id: UUID,
        room_type_data: RoomTypeUpdate
    ):
        try:
            room_type = RoomTypeService.update_room_type(
                db, room_type_id, room_type_data
            )

            if room_type is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Room type not found"
                )

            return room_type

        except DuplicateRoomTypeNameError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Room type name already exists"
            )

    # Xóa RoomType
    @staticmethod
    def delete_room_type(db: Session, room_type_id: UUID):
        result = RoomTypeService.delete_room_type(
            db, room_type_id
        )

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room type not found"
            )

        return {"message": "Room type deleted successfully"}
