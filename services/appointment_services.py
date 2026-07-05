from sqlalchemy.orm import Session
from models.appointment import Appointment

def appointment_exists(
    appointment_id: str,
    db: Session
):
    return (
        db.query(Appointment)
        .filter(
            Appointment.appointment_id
            ==
            appointment_id
        )
        .first()
    )

def doctor_booked(
    doctor,
    date,
    time,
    db
):
    return (
        db.query(Appointment)
        .filter(
            Appointment.doctor_name
            == doctor,
            Appointment.appointment_date
            == date,
            Appointment.appointment_time
            == time
        )
        .first()
    )