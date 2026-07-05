from __future__ import annotations
from typing import TYPE_CHECKING
from pydantic import BaseModel
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, relationship
from sqlalchemy import String, Integer, DateTime, Time, DECIMAL, ForeignKey
from typing import List
import datetime

if TYPE_CHECKING:
    from models.doctor import Doctor
    from models.available_slots import AvailableSlot

from db import Base



class Appointment(Base):
    __tablename__ = "appointments"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True, unique=True)
    appointment_id: Mapped[str] = mapped_column(String(30), unique=True)
    patient_name: Mapped[str] = mapped_column(String(100))
    patient_age: Mapped[int] = mapped_column(Integer)
    patient_gender: Mapped[str] = mapped_column(String(100))
    doctor_name: Mapped[str] = mapped_column(String(30))
    appointment_date: Mapped[datetime.datetime] = mapped_column(DateTime)
    appointment_time: Mapped[datetime.time] = mapped_column(Time)
    consultation_fee: Mapped[DECIMAL] = mapped_column(DECIMAL(10, 2))
    appointment_status: Mapped[str] = mapped_column(String(50),default="Not Appointed")
    contact_number: Mapped[str] = mapped_column(String(50))
    doctor_id: Mapped[int | None] = mapped_column(ForeignKey("doctors.id"))
    slot_id: Mapped[int | None] = mapped_column(ForeignKey("available_slots.id"))
    doctor = relationship(
        "Doctor",
        back_populates="appointments"
    )

    slot = relationship(
        "AvailableSlot",
        back_populates="appointment",
        uselist=False
    )