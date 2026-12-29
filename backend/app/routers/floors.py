from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from uuid import UUID

from app.database.dependencies import get_db
from app.controllers.floor import FloorController

from app.schemas import (
    APIResponse,
    FloorResponse,
    FloorCreate,
    FloorUpdate
)

router = APIRouter(
    prefix="/floors",
    tags=["Floors"]
)


# GET: Lấy toàn bộ Floor
@router.get(
    "/",
    response_model=APIResponse[list[FloorResponse]]
)
def get_all_floors(db: Session = Depends(get_db)):
    floors = FloorController.get_all_floors(db)

    return APIResponse(
        status="success",
        message="Floors retrieved successfully",
        data=floors
    )


# GET: Lấy Floor theo ID
@router.get(
    "/{floor_id}",
    response_model=APIResponse[FloorResponse]
)
def get_floor_by_id(
    floor_id: UUID,
    db: Session = Depends(get_db)
):
    floor = FloorController.get_floor_by_id(db, floor_id)

    return APIResponse(
        status="success",
        message="Floor retrieved successfully",
        data=floor
    )


# POST: Tạo Floor
@router.post(
    "/",
    response_model=APIResponse[FloorResponse],
    status_code=status.HTTP_201_CREATED
)
def create_floor(
    floor_data: FloorCreate,
    db: Session = Depends(get_db)
):
    floor = FloorController.create_floor(db, floor_data)

    return APIResponse(
        status="success",
        message="Floor created successfully",
        data=floor
    )


# PUT: Cập nhật Floor
@router.put(
    "/{floor_id}",
    response_model=APIResponse[FloorResponse]
)
def update_floor(
    floor_id: UUID,
    floor_data: FloorUpdate,
    db: Session = Depends(get_db)
):
    floor = FloorController.update_floor(
        db, floor_id, floor_data
    )

    return APIResponse(
        status="success",
        message="Floor updated successfully",
        data=floor
    )


# DELETE: Xóa Floor
@router.delete(
    "/{floor_id}",
    response_model=APIResponse[None]
)
def delete_floor(
    floor_id: UUID,
    db: Session = Depends(get_db)
):
    FloorController.delete_floor(db, floor_id)

    return APIResponse(
        status="success",
        message="Floor deleted successfully",
        data=None
    )