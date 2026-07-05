from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, DECIMAL
from db import Base

if TYPE_CHECKING:
    from models.available_slots import AvailableSlot
    from models.appointment import Appointment

class Doctor(Base):
    __tablename__ = "doctors"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    doctor_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    department: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    specialization: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    consultation_fee: Mapped[float | None] = mapped_column(
        DECIMAL(10, 2),
        nullable=True
    )

    # Relationships
    slots = relationship(
        "AvailableSlot",
        back_populates="doctor",
        cascade="all, delete-orphan"
    )

    appointments = relationship(
        "Appointment",
        back_populates="doctor"
    )