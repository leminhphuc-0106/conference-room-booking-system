
from sqlalchemy.orm import Session
from uuid import UUID

from app.models.room_type import RoomType
from app.schemas.room_type import RoomTypeCreate, RoomTypeUpdate


class DuplicateRoomTypeNameError(Exception):
    pass


class RoomTypeService:

    # Kiểm tra trùng tên RoomType
    @staticmethod
    def _check_duplicate(db: Session, name: str, exclude_id: UUID | None = None) -> bool:
        query = db.query(RoomType).filter(RoomType.room_type_name == name)

        if exclude_id is not None:
            query = query.filter(RoomType.room_type_id != exclude_id)

        return query.first() is not None

    # Lấy toàn bộ RoomType
    @staticmethod
    def get_all_room_types(db: Session):
        return db.query(RoomType).all()

    # Lấy RoomType theo ID
    @staticmethod
    def get_room_type_by_id(db: Session, room_type_id: UUID):
        return db.query(RoomType).filter(
            RoomType.room_type_id == room_type_id
        ).first()

    # Tạo RoomType
    @staticmethod
    def create_room_type(db: Session, room_type_data: RoomTypeCreate):
        if RoomTypeService._check_duplicate(db, room_type_data.room_type_name):
            raise DuplicateRoomTypeNameError()

        new_room_type = RoomType(
            room_type_name=room_type_data.room_type_name,
            room_type_description=room_type_data.room_type_description,
            room_type_capacity=room_type_data.room_type_capacity
        )

        db.add(new_room_type)
        db.commit()
        db.refresh(new_room_type)
        return new_room_type

    # Cập nhật RoomType
    @staticmethod
    def update_room_type(db: Session, room_type_id: UUID, room_type_data: RoomTypeUpdate):
        room_type = RoomTypeService.get_room_type_by_id(db, room_type_id)
        if room_type is None:
            return None

        update_data = room_type_data.model_dump(exclude_unset=True)

        if "room_type_name" in update_data:
            if RoomTypeService._check_duplicate(
                db, update_data["room_type_name"], room_type_id
            ):
                raise DuplicateRoomTypeNameError()

        for key, value in update_data.items():
            setattr(room_type, key, value)

        db.commit()
        db.refresh(room_type)
        return room_type

    # Xóa RoomType
    @staticmethod
    def delete_room_type(db: Session, room_type_id: UUID):
        room_type = RoomTypeService.get_room_type_by_id(db, room_type_id)
        if room_type is None:
            return False

        db.delete(room_type)
        db.commit()
        return True
