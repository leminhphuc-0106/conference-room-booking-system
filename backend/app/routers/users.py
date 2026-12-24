from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.database.dependencies import get_db
from app.controllers.user_controller import UserController

from app.schemas.user import (
    UserCreate,
    UserUpdate,
    UserResponse
)


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# GET: Lấy toàn bộ User
@router.get(
    "/",
    response_model=list[UserResponse],
    status_code=status.HTTP_200_OK
)
def get_all_users(db: Session = Depends(get_db)):
    return UserController.get_all_users(db)


# GET: Lấy User theo ID
@router.get(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def get_user_by_id(
    user_id: UUID,
    db: Session = Depends(get_db)
):
    return UserController.get_user_by_id(db, user_id)


# POST: Tạo User
@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    return UserController.create_user(db, user_data)


# PUT: Cập nhật User
@router.put(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def update_user(
    user_id: UUID,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):
    return UserController.update_user(
        db, user_id, user_data
    )


# DELETE: Xóa User
@router.delete(
    "/{user_id}",
    status_code=status.HTTP_200_OK
)
def delete_user(
    user_id: UUID,
    db: Session = Depends(get_db)
):
    return UserController.delete_user(db, user_id)
