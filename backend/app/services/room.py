from uuid import UUID
from sqlalchemy.orm import Session
from app.models.room import Room
from app.models.room_type import RoomType
from app.models.floor import Floor
from app.schemas.room import RoomCreate, RoomUpdate
from sqlalchemy.orm import Session, joinedload, selectinload


class RoomNotFoundError(Exception):
    pass

class RoomTypeNotFoundError(Exception):
    pass

class FloorNotFoundError(Exception):
    pass

class InvalidRoomDataError(Exception):
    pass

class RoomNameDuplicateError(Exception):
    pass

class RoomService:
    # Kiểm tra Room có tồn tại không
    @staticmethod
    def _get_room(db: Session, room_id: UUID):
        room = db.query(Room).filter(
            Room.room_id == room_id
        ).first()

        if not room:
            raise RoomNotFoundError()

        return room

    # Kiểm tra RoomType có tồn tại không
    @staticmethod
    def _check_room_type(db: Session, room_type_id: UUID):
        room_type = db.query(RoomType).filter(
            RoomType.room_type_id == room_type_id
        ).first()

        if not room_type:
            raise RoomTypeNotFoundError()

    # Kiểm tra Floor có tồn tại không
    @staticmethod
    def _check_floor(db: Session, floor_id: UUID | None):
        if floor_id is None:
            return

        floor = db.query(Floor).filter(
            Floor.floor_id == floor_id
        ).first()

        if not floor:
            raise FloorNotFoundError()

    # Kiểm tra Room có bị trùng tên không
    @staticmethod
    def _check_room_name(
        db: Session,
        room_name: str,
        exclude_room_id: UUID | None = None
    ):
        query = db.query(Room).filter(
            Room.room_name == room_name
        )

        if exclude_room_id is not None:
            query = query.filter(Room.room_id != exclude_room_id)

        if query.first():
            raise RoomNameDuplicateError("Room name already exists")
        
    # Lấy Room kèm RoomType và Images
    @staticmethod
    def _get_room_with_relations(db: Session, room_id: UUID):
        room = (
            db.query(Room)
            .options(
                joinedload(Room.room_type_detail),
                selectinload(Room.images)
            )
            .filter(Room.room_id == room_id)
            .first()
        )

        if not room:
            raise RoomNotFoundError()

        return room
    
    # Lấy toàn bộ Room kèm RoomType và Images
    @staticmethod
    def get_all_rooms(db: Session):
        return (
            db.query(Room)
            .options(
                joinedload(Room.room_type_detail),
                selectinload(Room.images)
            )
            .all()
        )
    
    # Lấy Room theo ID
    @staticmethod
    def get_room_by_id(db: Session, room_id: UUID):
        return RoomService._get_room_with_relations(db, room_id)

    # Tạo Room
    @staticmethod
    def create_room(db: Session, room_data: RoomCreate):
        RoomService._check_room_name(
            db, room_data.room_name
        )

        RoomService._check_room_type(db, room_data.room_type)
        RoomService._check_floor(db, room_data.room_floor)

        new_room = Room(**room_data.model_dump())

        db.add(new_room)
        db.commit()

        return RoomService._get_room_with_relations(
            db, new_room.room_id
        )

    # Cập nhật Room
    @staticmethod
    def update_room(
        db: Session,
        room_id: UUID,
        room_data: RoomUpdate
    ):
        room = RoomService._get_room(db, room_id)

        update_data = room_data.model_dump(exclude_unset=True)

        # Kiểm tra các trường không được phép null
        for field in ["room_name", "room_type", "room_status"]:
            if field in update_data and update_data[field] is None:
                raise InvalidRoomDataError(
                    f"{field} cannot be null"
                )

        # Kiểm tra RoomName nếu có cập nhật
        if "room_name" in update_data:
            RoomService._check_room_name(
                db,
                update_data["room_name"],
                exclude_room_id=room_id
            )

        # Kiểm tra RoomType nếu có cập nhật
        if "room_type" in update_data:
            RoomService._check_room_type(
                db, update_data["room_type"]
            )

        # Kiểm tra Floor nếu có cập nhật
        if "room_floor" in update_data:
            RoomService._check_floor(
                db, update_data["room_floor"]
            )

        for key, value in update_data.items():
            setattr(room, key, value)

        db.commit()

        return RoomService._get_room_with_relations(
            db, room_id
        )

    # Xóa Room
    @staticmethod
    def delete_room(db: Session, room_id: UUID):
        room = RoomService._get_room(db, room_id)

        db.delete(room)
        db.commit()

        return True