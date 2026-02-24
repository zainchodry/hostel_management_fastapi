# app/schemas/student_profile.py
from pydantic import BaseModel
from datetime import datetime


class StudentProfileCreate(BaseModel):
    roll_number: str
    phone: str
    father_name: str
    cnic: str
    emergency_contact: str


class StudentProfileResponse(BaseModel):
    id: int
    user_id: int
    roll_number: str
    phone: str
    father_name: str
    cnic: str
    emergency_contact: str
    admission_date: datetime

    class Config:
        from_attributes = True