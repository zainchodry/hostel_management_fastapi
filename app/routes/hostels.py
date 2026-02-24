from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.hostel import Hostel
from app.schemas.hostel import HostelCreate, HostelResponse, HostelUpdate
from app.utils.dependencies import get_db, require_admin, require_staff, get_current_user

router = APIRouter(prefix="/api/hostels", tags=["Hostels"])

@router.post("/", response_model=HostelResponse)
def create_hostel(data: HostelCreate, db: Session = Depends(get_db), user=Depends(require_admin)):
    hostel = Hostel(**data.dict())
    db.add(hostel)
    db.commit()
    db.refresh(hostel)
    return hostel

@router.get("/", response_model=list[HostelResponse])
def list_hostels(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Hostel).all()

@router.get("/{id}", response_model=HostelResponse)
def get_hostel(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    hostel = db.query(Hostel).filter(Hostel.id == id).first()
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    return hostel

@router.put("/{id}", response_model=HostelResponse)
def update_hostel(id: int, data: HostelUpdate, db: Session = Depends(get_db), user=Depends(require_admin)):
    hostel = db.query(Hostel).filter(Hostel.id == id).first()
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(hostel, key, value)
    db.commit()
    db.refresh(hostel)
    return hostel

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hostel(id: int, db: Session = Depends(get_db), user=Depends(require_admin)):
    hostel = db.query(Hostel).filter(Hostel.id == id).first()
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    db.delete(hostel)
    db.commit()