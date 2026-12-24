
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from uuid import UUID

from app.services.role_service import RoleService
from app.schemas.role import RoleCreate, RoleUpdate


class RoleController:

    @staticmethod
    def get_all_roles(db: Session):
        return RoleService.get_all_roles(db)

    @staticmethod
    def create_role(db: Session, role_data: RoleCreate):
        return RoleService.create_role(db, role_data)

    @staticmethod
    def update_role(
        db: Session,
        role_id: UUID,
        role_data: RoleUpdate
    ):
        role = RoleService.update_role(db, role_id, role_data)

        if role is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found"
            )

        return role

    @staticmethod
    def delete_role(db: Session, role_id: UUID):
        result = RoleService.delete_role(db, role_id)

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found"
            )

        return {"message": "Role deleted successfully"}
