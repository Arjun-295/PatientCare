from models.appointment import Appointment
from models.available_slots import AvailableSlot, SlotStatus
from models.doctor import Doctor
from schema.appointment import AppointmentSchema, AppointmentSchemaUpdate, AppointmentStatusUpdate
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from db import get_db
from sqlalchemy import Select
from utils.create_app_id import generate_app_id
import time
import asyncio
from exceptions import (
    InvalidAge,
    InvalidConsultationFee,
    AlreadyBooked,
    AppException,
    AppointmentAlreadyExists,
    NotFoundError
)
from datetime import date, datetime

def get_appointments(db: Session, patient_name: str | None = None):
    query = db.query(Appointment).options(joinedload(Appointment.doctor))
    if patient_name:
        query = query.filter(Appointment.patient_name == patient_name)
    all_appointments = query.all()
    return all_appointments

def create_appointment(appointment: AppointmentSchema, db: Session)-> Appointment | None:
    if appointment.patient_age < 1:
        raise InvalidAge(
            appointment.patient_age
        )
    if appointment.consultation_fee <= 0:
        raise InvalidConsultationFee(
            appointment.consultation_fee
        )
    
    try:
        # Fetch slot with_for_update to lock it
        slot = db.query(AvailableSlot).filter(AvailableSlot.id == appointment.slot_id).with_for_update().first()
        
        if not slot:
            raise NotFoundError(message="Slot not found", resource="Slot")
        
        if slot.slot_status != SlotStatus.AVAILABLE:
            raise AlreadyBooked(
                "Requested slot is already booked or blocked."
            )
        
        # Verify doctor
        doctor = db.query(Doctor).filter(Doctor.id == appointment.doctor_id).first()
        if not doctor:
            raise NotFoundError(message="Doctor not found", resource="Doctor")
            
        if slot.doctor_id != doctor.id:
            raise AppException(status_code=400, message="Slot does not belong to the selected doctor", error_code="INVALID_SLOT")

        # Validate date and time match the slot
        if slot.slot_date != appointment.appointment_date or slot.slot_time != appointment.appointment_time:
            raise AppException(status_code=400, message="Provided date and time do not match the selected slot", error_code="INVALID_TIME_OR_DATE")

        # Set slot status to BOOKED
        slot.slot_status = SlotStatus.BOOKED

        # Prepare Appointment
        new_appointment = Appointment(
            patient_name=appointment.patient_name,
            patient_age=appointment.patient_age,
            patient_gender=appointment.patient_gender,
            doctor_id=appointment.doctor_id,
            slot_id=appointment.slot_id,
            consultation_fee=appointment.consultation_fee,
            contact_number=appointment.contact_number,
            appointment_status="Appointed",
            doctor_name=doctor.doctor_name,
            appointment_date=datetime.combine(slot.slot_date, datetime.min.time()),
            appointment_time=slot.slot_time,
            appointment_id=generate_app_id()
        )

        db.add(new_appointment)
        db.commit()
        db.refresh(new_appointment)

        return new_appointment

    except AppException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise AppException(status_code=500, message=str(e), error_code="INTERNAL_ERROR")


def update_appointment_status(appointment_id: int, status_update: AppointmentStatusUpdate, db: Session):
    try:
        # Fetch appointment with lock
        appointment = db.query(Appointment).filter(Appointment.id == appointment_id).with_for_update().first()
        if not appointment:
            raise NotFoundError(message="Appointment not found", resource="Appointment")

        old_status = appointment.appointment_status
        new_status = status_update.appointment_status.upper()
        
        appointment.appointment_status = new_status
        
        # Lifecycle logic: if cancelled, free up the slot
        if new_status == "CANCELLED" and old_status != "CANCELLED":
            if appointment.slot_id:
                slot = db.query(AvailableSlot).filter(AvailableSlot.id == appointment.slot_id).first()
                if slot:
                    slot.slot_status = SlotStatus.AVAILABLE

        db.commit()
        db.refresh(appointment)
        
        return appointment
    except AppException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise AppException(status_code=500, message=str(e), error_code="INTERNAL_ERROR")


def update_appointment(new_appointment: AppointmentSchemaUpdate, id: int, db: Session):
    existing_appointment = db.query(Appointment).filter(Appointment.id == id).first()
    
    update_data = new_appointment.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_appointment, key, value)

    db.commit()
    db.refresh(existing_appointment)
    
    return existing_appointment

def delete_appointment(id: int, db: Session):
    existing_appointment = db.query(Appointment).filter(Appointment.id == id).first()

    db.delete(existing_appointment)
    db.commit()

    return {"message": "User Deleted Successfully"}

def send_confirmation(name: str, appointment_id: str):
    print(f"Appointment Confirmed for {name} with appointment id: {appointment_id}")

def get_appointment_by_id(appointment_id: str, db: Session):
    appointment = db.query(Appointment).filter(Appointment.appointment_id == appointment_id).first()
    if appointment is None:
        return None
    return appointment