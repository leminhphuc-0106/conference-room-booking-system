from sqlalchemy.orm import Session
from uuid import UUID
from pwdlib import PasswordHash
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

password_hash = PasswordHash.recommended()

class DuplicateEmailError(Exception):
    pass


class DuplicatePhoneError(Exception):
    pass


class UserService:
    DEFAULT_USER_ROLE = "708aa56b-87db-4e40-9a21-171abcce1476"

    # Kiểm tra dữ liệu trùng
    @staticmethod
    def _check_duplicate(
        db: Session,
        field: str,
        value: str,
        exclude_user_id: UUID | None = None
    ) -> bool:
        column = getattr(User, field)
        query = db.query(User).filter(column == value)

        if exclude_user_id is not None:
            query = query.filter(User.user_id != exclude_user_id)

        return query.first() is not None

    # Lấy toàn bộ User
    @staticmethod
    def get_all_users(db: Session):
        return db.query(User).all()

    # Lấy User theo ID
    @staticmethod
    def get_user_by_id(db: Session, user_id: UUID):
        return db.query(User).filter(User.user_id == user_id).first()

    # Tạo User
    @staticmethod
    def create_user(db: Session, user_data: UserCreate):
        if UserService._check_duplicate(db, "user_email", user_data.user_email):
            raise DuplicateEmailError()

        if UserService._check_duplicate(db, "user_numberphone", user_data.user_numberphone):
            raise DuplicatePhoneError()

        hashed_password = password_hash.hash(user_data.user_password)

        new_user = User(
            user_lastname=user_data.user_lastname,
            user_firstname=user_data.user_firstname,
            user_birthday=user_data.user_birthday,
            user_sex=user_data.user_sex,
            user_numberphone=user_data.user_numberphone,
            user_email=user_data.user_email,
            user_password=hashed_password,
            user_role=UserService.DEFAULT_USER_ROLE
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    # Cập nhật User
    @staticmethod
    def update_user(db: Session, user_id: UUID, user_data: UserUpdate):
        user = UserService.get_user_by_id(db, user_id)
        if user is None:
            return None

        update_data = user_data.model_dump(exclude_unset=True)

        if "user_email" in update_data:
            if UserService._check_duplicate(db, "user_email", update_data["user_email"], user_id):
                raise DuplicateEmailError()

        if "user_numberphone" in update_data:
            if UserService._check_duplicate(db, "user_numberphone", update_data["user_numberphone"], user_id):
                raise DuplicatePhoneError()

        for key, value in update_data.items():
            setattr(user, key, value)

        db.commit()
        db.refresh(user)
        return user

    # Xóa User
    @staticmethod
    def delete_user(db: Session, user_id: UUID):
        user = UserService.get_user_by_id(db, user_id)
        if user is None:
            return False

        db.delete(user)
        db.commit()
        return True
