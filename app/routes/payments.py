from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.payment import Payment, PaymentStatusEnum
from app.schemas.payment import PaymentCreate, PaymentResponse, PaymentUpdate
from app.utils.dependencies import get_db, require_staff, require_student, get_current_user

router = APIRouter(prefix="/api/payments", tags=["Payments"])

@router.post("/", response_model=PaymentResponse)
def create_payment(data: PaymentCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    payment = Payment(**data.dict())
    if user.role == "STUDENT":
        payment.student_id = user.id
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment

@router.get("/", response_model=list[PaymentResponse])
def list_payments(db: Session = Depends(get_db), user=Depends(require_staff)):
    return db.query(Payment).all()

@router.get("/my", response_model=list[PaymentResponse])
def my_payments(db: Session = Depends(get_db), user=Depends(require_student)):
    return db.query(Payment).filter(Payment.student_id == user.id).all()

@router.put("/{id}/status", response_model=PaymentResponse)
def update_payment_status(id: int, data: PaymentUpdate, db: Session = Depends(get_db), user=Depends(require_staff)):
    payment = db.query(Payment).filter(Payment.id == id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    if data.status:
        payment.status = data.status
    if data.amount_paid is not None:
        payment.amount_paid = data.amount_paid
    db.commit()
    db.refresh(payment)
    return payment