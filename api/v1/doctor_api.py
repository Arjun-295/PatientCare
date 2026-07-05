from fastapi import APIRouter, Depends, Query, HTTPException
from db import get_db
from sqlalchemy.orm import Session
from crud.doctor_crud import get_doctors, create_doctor, generate_slots, get_available_slots
from schema.doctor_schema import DoctorCreate, DoctorResponse
from schema.available_slots_schema import AvailableSlotResponse
from schema.appointment import AppointmentSchemaUpdate, AppointmentStatusUpdate
from crud.appointment import update_appointment_status, update_appointment
from typing import List
from datetime import date

router = APIRouter(tags=["doctor"])

@router.get("/doctors", response_model=List[DoctorResponse])
def get_doctors_api(
    department: str | None = Query(None, description="Filter by department"),
    specialization: str | None = Query(None, description="Filter by specialization"),
    db: Session = Depends(get_db)
):
    return get_doctors(db, department, specialization)

@router.post("/doctors", response_model=DoctorResponse, status_code=201)
def create_doctor_api(doctor: DoctorCreate, db: Session = Depends(get_db)):
    return create_doctor(doctor, db)

@router.post("/doctors/{doctor_id}/slots", response_model=List[AvailableSlotResponse], status_code=201)
def generate_slots_api(doctor_id: int, slot_date: date, db: Session = Depends(get_db)):
    return generate_slots(doctor_id, slot_date, db)

@router.get("/doctors/{doctor_id}/slots", response_model=List[AvailableSlotResponse])
def get_available_slots_api(doctor_id: int, db: Session = Depends(get_db)):
    return get_available_slots(doctor_id, db)

@router.patch("/doctors/appointments/{id}/status")
def update_appointments_status_api(id: int, status_update: AppointmentStatusUpdate, db: Session = Depends(get_db)):
    updated = update_appointment_status(id, status_update, db)
    return {"message": f"Appointment status updated to {updated.appointment_status}"}

@router.patch("/doctors/appointments/{id}")
def update_appointments_api(new_appointment: AppointmentSchemaUpdate, id: int, db: Session = Depends(get_db)):
    updated_appointments = update_appointment(new_appointment, id, db)
    if updated_appointments is None:
        raise HTTPException(status_code=404, detail="Appointment Not Found")
    return {"message": "Appointment is Updated"}