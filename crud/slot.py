from sqlalchemy.orm import Session
from models.available_slots import AvailableSlot

def get_all_slots(db: Session, doctor_id: int = None):
    if doctor_id is None:
        slots = db.query(AvailableSlot).all()
        return slots
    slots = db.query(AvailableSlot).filter(AvailableSlot.doctor_id == doctor_id).all()
    return slots

def available_slots(db: Session):
    slots = db.query(AvailableSlot).filter(AvailableSlot.slot_status == "AVAILABLE").all()
    return slots