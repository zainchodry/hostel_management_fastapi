from fastapi import FastAPI
from app.database import Base, engine

from app.routes import (
    accounts,
    hostels,
    rooms,
    allocations,
    payments,
    complaints,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hostel Management System")

app.include_router(accounts.router)
app.include_router(hostels.router)
app.include_router(rooms.router)
app.include_router(allocations.router)
app.include_router(payments.router)
app.include_router(complaints.router)