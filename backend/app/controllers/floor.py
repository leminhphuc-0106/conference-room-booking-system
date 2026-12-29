from uuid import UUID
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.services.floor import (
    FloorService,
    FloorNotFoundError,
    InvalidFloorDataError
)

from app.schemas.floor import FloorCreate, FloorUpdate


class FloorController:

    # Lấy toàn bộ Floor
    @staticmethod
    def get_all_floors(db: Session):
        return FloorService.get_all_floors(db)

    # Lấy Floor theo ID
    @staticmethod
    def get_floor_by_id(db: Session, floor_id: UUID):
        try:
            return FloorService.get_floor_by_id(db, floor_id)

        except FloorNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Floor not found"
            )

    # Tạo Floor
    @staticmethod
    def create_floor(db: Session, floor_data: FloorCreate):
        return FloorService.create_floor(db, floor_data)

    # Cập nhật Floor
    @staticmethod
    def update_floor(
        db: Session,
        floor_id: UUID,
        floor_data: FloorUpdate
    ):
        try:
            return FloorService.update_floor(
                db, floor_id, floor_data
            )

        except FloorNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Floor not found"
            )

        except InvalidFloorDataError as e:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(e)
            )

    # Xóa Floor
    @staticmethod
    def delete_floor(db: Session, floor_id: UUID):
        try:
            return FloorService.delete_floor(db, floor_id)

        except FloorNotFoundError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Floor not found"
            )