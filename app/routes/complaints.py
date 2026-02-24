from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.complaint import Complaint
from app.schemas.complaint import ComplaintCreate, ComplaintResponse, ComplaintAdminUpdate
from app.utils.dependencies import get_db, require_student, require_staff

router = APIRouter(prefix="/api/complaints", tags=["Complaints"])

@router.post("/", response_model=ComplaintResponse)
def create_complaint(data: ComplaintCreate, db: Session = Depends(get_db), user=Depends(require_student)):
    complaint = Complaint(**data.dict(), student_id=user.id)
    db.add(complaint)
    db.commit()
    db.refresh(complaint)
    return complaint

@router.get("/", response_model=list[ComplaintResponse])
def list_complaints(db: Session = Depends(get_db), user=Depends(require_staff)):
    return db.query(Complaint).all()

@router.get("/my", response_model=list[ComplaintResponse])
def my_complaints(db: Session = Depends(get_db), user=Depends(require_student)):
    return db.query(Complaint).filter(Complaint.student_id == user.id).all()

@router.patch("/{complaint_id}", response_model=ComplaintResponse)
def update_complaint(complaint_id: int, data: ComplaintAdminUpdate, db: Session = Depends(get_db), user=Depends(require_staff)):
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(complaint, key, value)
    db.commit()
    db.refresh(complaint)
    return complaint