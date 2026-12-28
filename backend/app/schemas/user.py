from datetime import date, datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    user_lastname: str = Field(min_length=1, max_length=100)
    user_firstname: str = Field(min_length=1, max_length=100)
    user_birthday: date
    user_sex: str = Field(min_length=1, max_length=10)
    user_numberphone: str = Field(min_length=1, max_length=15)
    user_email: EmailStr


# Đăng ký tài khoản
class UserCreate(UserBase):
    user_password: str = Field(min_length=8, max_length=255)


# Cập nhật thông tin
class UserUpdate(BaseModel):
    user_lastname: str | None = Field(default=None, max_length=100)
    user_firstname: str | None = Field(default=None, max_length=100)
    user_birthday: date | None = None
    user_sex: str | None = Field(default=None, max_length=10)
    user_numberphone: str | None = Field(default=None, max_length=15)
    user_email: EmailStr | None = None
    user_password: str | None = Field(default=None, min_length=8, max_length=255)


# Trả thông tin User
class UserResponse(UserBase):
    user_id: UUID
    user_role: UUID
    user_date_created: datetime | None = None
    user_date_updated: datetime | None = None
    user_status: int

    model_config = ConfigDict(from_attributes=True)