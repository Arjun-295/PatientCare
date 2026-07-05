from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
import datetime

class AppointmentSchemaBase(BaseModel):
    id: int
    appointment_id: str
    patient_name: str
    patient_age: int
    patient_gender: str
    doctor_id: int
    slot_id: int
    consultation_fee: Decimal
    appointment_status: str
    contact_number: str

    class Config:
        from_attributes = True

class AppointmentSchema(BaseModel):
    patient_name: str
    patient_age: int
    patient_gender: str
    doctor_id: int
    slot_id: int
    appointment_date: datetime.date
    appointment_time: datetime.time
    consultation_fee: Decimal
    contact_number: str

class AppointmentSchemaUpdate(BaseModel):
    appointment_status: Optional[str] = None
    contact_number: Optional[str] = None

class AppointmentStatusUpdate(BaseModel):
    appointment_status: str
