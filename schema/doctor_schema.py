from pydantic import BaseModel, Field
from decimal import Decimal
from typing import Optional


class DoctorBase(BaseModel):
    doctor_name: str = Field(
        ...,
        min_length=3,
        max_length=100
    )

    department: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    specialization: Optional[str] = None

    consultation_fee: Decimal = Field(
        ...,
        gt=0
    )

class DoctorCreate(DoctorBase):
    pass

class DoctorUpdate(BaseModel):
    doctor_name: Optional[str] = None
    department: Optional[str] = None
    specialization: Optional[str] = None
    consultation_fee: Optional[Decimal] = None

class DoctorResponse(DoctorBase):
    id: int

    class Config:
        from_attributes = True