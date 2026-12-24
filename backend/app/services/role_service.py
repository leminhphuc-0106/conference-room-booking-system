from sqlalchemy.orm import Session
from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate


class RoleService:
    #Lấy tất cả role
    @staticmethod
    def get_all_roles(db: Session):
        return db.query(Role).all()

    #Tạo role mới
    @staticmethod
    def create_role(db: Session, role_data: RoleCreate):
        new_role = Role(
            role_name=role_data.role_name,
            role_description=role_data.role_description
        )

        db.add(new_role)
        db.commit()
        db.refresh(new_role)

        return new_role

    #Cập nhật role
    @staticmethod
    def update_role(db: Session, role_id, role_data: RoleUpdate):
        role = db.query(Role).filter(
            Role.role_id == role_id
        ).first()

        if role is None:
            return None

        update_data = role_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(role, key, value)

        db.commit()
        db.refresh(role)

        return role

    #Xóa role 
    @staticmethod
    def delete_role(db: Session, role_id):
        role = db.query(Role).filter(
            Role.role_id == role_id
        ).first()

        if role is None:
            return False

        db.delete(role)
        db.commit()

        return True