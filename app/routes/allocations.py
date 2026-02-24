from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from app.models.allocation import RoomAllocation, AllocationStatusEnum
from app.schemas.allocation import AllocationCreate, AllocationResponse
from app.utils.dependencies import get_db, require_admin, require_staff, require_student

router = APIRouter(prefix="/api/allocations", tags=["Allocations"])

@router.post("/", response_model=AllocationResponse)
def allocate_room(data: AllocationCreate, db: Session = Depends(get_db), user=Depends(require_staff)):
    allocation = RoomAllocation(**data.dict())
    db.add(allocation)
    db.commit()
    db.refresh(allocation)
    return allocation

@router.get("/", response_model=list[AllocationResponse])
def list_allocations(db: Session = Depends(get_db), user=Depends(require_staff)):
    return db.query(RoomAllocation).all()

@router.get("/my", response_model=list[AllocationResponse])
def my_allocations(db: Session = Depends(get_db), user=Depends(require_student)):
    return db.query(RoomAllocation).filter(RoomAllocation.student_id == user.id).all()

@router.post("/{id}/checkout", response_model=AllocationResponse)
def checkout_allocation(id: int, db: Session = Depends(get_db), user=Depends(require_staff)):
    allocation = db.query(RoomAllocation).filter(RoomAllocation.id == id).first()
    if not allocation:
        raise HTTPException(status_code=404, detail="Allocation not found")
    allocation.status = AllocationStatusEnum.CHECKED_OUT
    allocation.checkout_at = datetime.utcnow()
    db.commit()
    db.refresh(allocation)
    return allocation