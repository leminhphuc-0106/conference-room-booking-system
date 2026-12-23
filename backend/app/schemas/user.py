from pydantic import BaseModel, EmailStr
from uuid import UUID

class UserCreate(BaseModel):
    user_lastname: str | None = None
    user_firstname: str | None = None
    user_email: EmailStr
    user_password: str


class UserResponse(BaseModel):
    user_id: UUID
    user_lastname: str | None
    user_firstname: str | None
    user_email: EmailStr

    model_config = {
        "from_attributes": True
    }

class UserUpdate(BaseModel):
    user_lastname: str | None = None
    user_firstname: str | None = None
    user_email: EmailStr | None = None