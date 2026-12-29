from uuid import UUID
from sqlalchemy.orm import Session
from app.models.floor import Floor
from app.schemas.floor import FloorCreate, FloorUpdate

class FloorNotFoundError(Exception):
    pass

class InvalidFloorDataError(Exception):
    pass


class FloorService:

    # Kiểm tra Floor có tồn tại không
    @staticmethod
    def _get_floor(db: Session, floor_id: UUID):
        floor = db.query(Floor).filter(
            Floor.floor_id == floor_id
        ).first()

        if not floor:
            raise FloorNotFoundError()

        return floor

    # Lấy toàn bộ Floor
    @staticmethod
    def get_all_floors(db: Session):
        return db.query(Floor).all()

    # Lấy Floor theo ID
    @staticmethod
    def get_floor_by_id(db: Session, floor_id: UUID):
        return FloorService._get_floor(db, floor_id)

    # Tạo Floor
    @staticmethod
    def create_floor(db: Session, floor_data: FloorCreate):
        new_floor = Floor(**floor_data.model_dump())

        db.add(new_floor)
        db.commit()
        db.refresh(new_floor)

        return new_floor

    # Cập nhật Floor
    @staticmethod
    def update_floor(
        db: Session,
        floor_id: UUID,
        floor_data: FloorUpdate
    ):
        floor = FloorService._get_floor(db, floor_id)

        update_data = floor_data.model_dump(exclude_unset=True)

        if "floor_name" in update_data and update_data["floor_name"] is None:
            raise InvalidFloorDataError(
                "floor_name cannot be null"
            )

        for key, value in update_data.items():
            setattr(floor, key, value)

        db.commit()
        db.refresh(floor)

        return floor

    # Xóa Floor
    @staticmethod
    def delete_floor(db: Session, floor_id: UUID):
        floor = FloorService._get_floor(db, floor_id)

        db.delete(floor)
        db.commit()

        return True