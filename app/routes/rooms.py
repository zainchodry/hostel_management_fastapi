from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.room import Room
from app.schemas.room import RoomCreate, RoomResponse, RoomUpdate
from app.utils.dependencies import get_db, require_admin, require_staff, get_current_user

router = APIRouter(prefix="/api/rooms", tags=["Rooms"])

@router.post("/", response_model=RoomResponse)
def create_room(data: RoomCreate, db: Session = Depends(get_db), user=Depends(require_staff)):
    room = Room(**data.dict())
    db.add(room)
    db.commit()
    db.refresh(room)
    return room

@router.get("/", response_model=list[RoomResponse])
def list_rooms(db: Session = Depends(get_db), user=Depends(require_staff)):
    return db.query(Room).all()

@router.get("/{id}", response_model=RoomResponse)
def get_room(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    room = db.query(Room).filter(Room.id == id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return room

@router.put("/{id}", response_model=RoomResponse)
def update_room(id: int, data: RoomUpdate, db: Session = Depends(get_db), user=Depends(require_staff)):
    room = db.query(Room).filter(Room.id == id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(room, key, value)
    db.commit()
    db.refresh(room)
    return room

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_room(id: int, db: Session = Depends(get_db), user=Depends(require_admin)):
    room = db.query(Room).filter(Room.id == id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    db.delete(room)
    db.commit()