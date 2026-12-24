
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.database.dependencies import get_db
from app.controllers.role_controller import RoleController
from app.schemas.role import RoleCreate, RoleUpdate, RoleResponse


router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


# GET: Lấy toàn bộ Role
@router.get(
    "/",
    response_model=list[RoleResponse],
    status_code=status.HTTP_200_OK
)
def get_all_roles(db: Session = Depends(get_db)):
    return RoleController.get_all_roles(db)


# POST: Tạo Role mới
@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_role(
    role_data: RoleCreate,
    db: Session = Depends(get_db)
):
    return RoleController.create_role(db, role_data)


# PUT: Cập nhật Role
@router.put(
    "/{role_id}",
    response_model=RoleResponse,
    status_code=status.HTTP_200_OK
)
def update_role(
    role_id: UUID,
    role_data: RoleUpdate,
    db: Session = Depends(get_db)
):
    return RoleController.update_role(db, role_id, role_data)


# DELETE: Xóa Role
@router.delete(
    "/{role_id}",
    status_code=status.HTTP_200_OK
)
def delete_role(
    role_id: UUID,
    db: Session = Depends(get_db)
):
    return RoleController.delete_role(db, role_id)
