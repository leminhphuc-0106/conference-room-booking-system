
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.database.dependencies import get_db
from app.controllers.user import UserController

from app.schemas import APIResponse, UserResponse, UserUpdate, UserCreate

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# GET: Lấy toàn bộ User
@router.get(
    "/",
    response_model=APIResponse[list[UserResponse]]
)
def get_all_users(db: Session = Depends(get_db)):
    users = UserController.get_all_users(db)

    return APIResponse(
        status="success",
        message="Users retrieved successfully",
        data=users
    )


# GET: Lấy User theo ID
@router.get(
    "/{user_id}",
    response_model=APIResponse[UserResponse]
)
def get_user_by_id(
    user_id: UUID,
    db: Session = Depends(get_db)
):
    user = UserController.get_user_by_id(db, user_id)

    return APIResponse(
        status="success",
        message="User retrieved successfully",
        data=user
    )


# POST: Tạo User
@router.post(
    "/",
    response_model=APIResponse[UserResponse],
    status_code=status.HTTP_201_CREATED
)
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    user = UserController.create_user(db, user_data)

    return APIResponse(
        status="success",
        message="User created successfully",
        data=user
    )


# PUT: Cập nhật User
@router.put(
    "/{user_id}",
    response_model=APIResponse[UserResponse],
    status_code=status.HTTP_200_OK
)
def update_user(
    user_id: UUID,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):
    user = UserController.update_user(
        db, user_id, user_data
    )

    return APIResponse(
        status="success",
        message="User updated successfully",
        data=user
    )


# DELETE: Xóa User
@router.delete(
    "/{user_id}",
    response_model=APIResponse[None],
    status_code=status.HTTP_200_OK
)
def delete_user(
    user_id: UUID,
    db: Session = Depends(get_db)
):
    UserController.delete_user(db, user_id)

    return APIResponse(
        status="success",
        message="User deleted successfully",
        data=None
    )
