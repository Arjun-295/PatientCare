from __future__ import annotations
from typing import TYPE_CHECKING, Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    Integer,
    ForeignKey,
    Date,
    Time,
    Enum
)

from datetime import date, time
import enum

from db import Base

if TYPE_CHECKING:
    from models.doctor import Doctor
    from models.appointment import Appointment

class SlotStatus(str, enum.Enum):
    AVAILABLE = "AVAILABLE"
    BOOKED = "BOOKED"
    BLOCKED = "BLOCKED"
    COMPLETED = "COMPLETED"


class AvailableSlot(Base):
    __tablename__ = "available_slots"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    doctor_id: Mapped[int] = mapped_column(
        ForeignKey("doctors.id"),
        nullable=False
    )

    slot_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    slot_time: Mapped[time] = mapped_column(
        Time,
        nullable=False
    )

    slot_status: Mapped[SlotStatus] = mapped_column(
        Enum(SlotStatus),
        default=SlotStatus.AVAILABLE
    )

    # Relationships
    doctor: Mapped["Doctor"] = relationship(
        "Doctor",
        back_populates="slots"
    )

    appointment: Mapped[Optional["Appointment"]] = relationship(
        "Appointment",
        back_populates="slot",
        uselist=False
    )