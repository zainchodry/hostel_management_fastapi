from sqlalchemy import Column, Integer, Float, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
import enum


class PaymentStatusEnum(str, enum.Enum):
    PENDING = "PENDING"
    PARTIAL = "PARTIAL"
    PAID = "PAID"


class PaymentMethodEnum(str, enum.Enum):
    CASH = "CASH"
    CARD = "CARD"
    ONLINE = "ONLINE"
    BANK = "BANK"


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    allocation_id = Column(Integer, ForeignKey("allocations.id"))
    total_amount = Column(Float, nullable=False)
    amount_paid = Column(Float, default=0)
    status = Column(Enum(PaymentStatusEnum), default=PaymentStatusEnum.PENDING)
    payment_method = Column(Enum(PaymentMethodEnum))
    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("User", back_populates="payments")
    allocation = relationship("RoomAllocation", back_populates="payments")