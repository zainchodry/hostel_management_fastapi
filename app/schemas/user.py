# app/schemas/user.py
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from app.models.user import RoleEnum


# ---------- Base ----------
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: RoleEnum


# ---------- Create ----------
class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str
    role: Optional[RoleEnum] = RoleEnum.STUDENT


# ---------- Login ----------
class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True