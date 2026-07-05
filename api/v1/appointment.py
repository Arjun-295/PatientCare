from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Query
from crud.appointment import (
    get_appointments,
    create_appointment,
    update_appointment,
    delete_appointment,
    send_confirmation,
    update_appointment_status
)
from db import get_db
from sqlalchemy.orm import Session
from schema.appointment import AppointmentSchema, AppointmentSchemaUpdate, AppointmentStatusUpdate
from exceptions import NotFoundError, AppointmentAlreadyExists

router = APIRouter(tags=['appointments'])

@router.get("/appointments")
def get_appointments_api(
    patient_name: str | None = Query(None, description="Filter by patient name"),
    db: Session = Depends(get_db)
):
    appointments = get_appointments(db, patient_name)
    if not appointments:
        raise NotFoundError(message="Scheduled Appointments Not Found", resource="Appointment")
    return appointments

@router.post("/appointments")
def create_appointments_api(appointment: AppointmentSchema, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    created_appointment = create_appointment(appointment, db)

    if created_appointment is None:
        raise AppointmentAlreadyExists(appointment_id="N/A")
        
    background_tasks.add_task(
        send_confirmation,
        created_appointment.patient_name,
        created_appointment.appointment_id
    )
    return {"message": "Appointment is Created", "appointed": created_appointment}


@router.delete("/appointments/{id}")
def delete_appointments_id(id: int, db: Session = Depends(get_db)):
    return delete_appointment(id, db)