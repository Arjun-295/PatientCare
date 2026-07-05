from enum import Enum
from datetime import date, time
from pydantic import BaseModel
from typing import Optional


class SlotStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    BOOKED = "BOOKED"
    BLOCKED = "BLOCKED"

class AvailableSlotBase(BaseModel):
    doctor_id: int

    slot_date: date

    slot_time: time

    slot_status: SlotStatus = SlotStatus.AVAILABLE

class AvailableSlotCreate(
    AvailableSlotBase
):
    pass

class AvailableSlotUpdate(
    BaseModel
):
    slot_date: Optional[date] = None

    slot_time: Optional[time] = None

    slot_status: Optional[
        SlotStatus
    ] = None

class AvailableSlotResponse(
    AvailableSlotBase
):
    id: int

    class Config:
        from_attributes = True