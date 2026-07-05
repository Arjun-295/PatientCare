from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from api.v1.appointment import router as appointment_router
from api.v1.doctor_api import router as doctor_router
from api.v1.slot import router as slot_router
from db import Base, engine
from exceptions import (
    AppException,
    AppointmentNotFound,
    AppointmentAlreadyExists,
    InvalidAge,
    InvalidAppointmentTimeOrDate,
    InvalidConsultationFee
)

from models.appointment import Appointment
from error_handlers.error_response import create_error_response

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Patient Appointment Management System", version="1.0.0",)

@app.exception_handler(AppException)
def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content= create_error_response(
            status_code=exc.status_code,
            message=exc.message,
            details=exc.details,
            error_code=exc.error_code
        )
    )

@app.exception_handler(Exception)
def other_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=create_error_response(
            status_code=500,
            message="Internal Server Error Occured",
            error_code="INTERNAL_SERVER_ERROR"
        )
    )

app.include_router(appointment_router)
app.include_router(doctor_router)
app.include_router(slot_router)