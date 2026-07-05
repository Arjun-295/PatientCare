from sqlalchemy.orm import Session
from models.doctor import Doctor
from models.available_slots import AvailableSlot, SlotStatus
from schema.doctor_schema import DoctorCreate
from datetime import date, datetime, timedelta
from exceptions import NotFoundError

def get_doctors(db: Session, department: str | None = None, specialization: str | None = None):
    query = db.query(Doctor)
    if department:
        query = query.filter(Doctor.department == department)
    if specialization:
        query = query.filter(Doctor.specialization == specialization)
    
    doctors = query.all()
    if not doctors:
        raise NotFoundError(message="Doctors not found", resource="Doctor")
    return doctors

def create_doctor(doctor: DoctorCreate, db: Session) -> Doctor:
    new_doctor = Doctor(**doctor.model_dump())
    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)
    return new_doctor

def generate_slots(doctor_id: int, slot_date: date, db: Session):
    # Check if doctor exists
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise NotFoundError(message="Doctor not found", resource="Doctor")

    # Generate 30 minute intervals from 9 AM to 5 PM
    start_time = datetime.combine(slot_date, datetime.min.time()).replace(hour=9, minute=0)
    end_time = datetime.combine(slot_date, datetime.min.time()).replace(hour=17, minute=0)
    
    slots_created = []
    current_time = start_time
    
    while current_time < end_time:
        new_slot = AvailableSlot(
            doctor_id=doctor_id,
            slot_date=slot_date,
            slot_time=current_time.time(),
            slot_status=SlotStatus.AVAILABLE
        )
        db.add(new_slot)
        slots_created.append(new_slot)
        current_time += timedelta(minutes=30)
        
    db.commit()
    return slots_created

def get_available_slots(doctor_id: int, db: Session):
    slots = db.query(AvailableSlot).filter(
        AvailableSlot.doctor_id == doctor_id,
        AvailableSlot.slot_status == SlotStatus.AVAILABLE
    ).order_by(AvailableSlot.slot_date, AvailableSlot.slot_time).all()
    
    return slots