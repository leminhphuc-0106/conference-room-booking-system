from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from uuid import UUID

from app.services.user_service import (
    UserService,
    DuplicateEmailError
)

from app.schemas.user import UserCreate, UserUpdate


class UserController:

    # Lấy toàn bộ User
    @staticmethod
    def get_all_users(db: Session):
        return UserService.get_all_users(db)

    # Lấy User theo ID
    @staticmethod
    def get_user_by_id(db: Session, user_id: UUID):
        user = UserService.get_user_by_id(db, user_id)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return user

    # Tạo User
    @staticmethod
    def create_user(db: Session, user_data: UserCreate):
        try:
            return UserService.create_user(db, user_data)

        except DuplicateEmailError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists"
            )

    # Cập nhật User
    @staticmethod
    def update_user(
        db: Session,
        user_id: UUID,
        user_data: UserUpdate
    ):
        try:
            user = UserService.update_user(
                db, user_id, user_data
            )

            if user is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )

            return user

        except DuplicateEmailError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists"
            )

    # Xóa User
    @staticmethod
    def delete_user(db: Session, user_id: UUID):
        result = UserService.delete_user(db, user_id)

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return {"message": "User deleted successfully"}
