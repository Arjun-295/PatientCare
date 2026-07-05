from typing import Optional, Dict, Any
from decimal import Decimal

class AppException(Exception):
    def __init__(
    self,
    message:str,
    details: Optional[Dict[str, Any]] = None,
    status_code: int = 500,
    error_code: str = 'Internal Server Error'
    ):
        self.status_code = status_code
        self.message = message
        self.details = details or {}
        self.error_code = error_code
        super().__init__(self.message)

class NotFoundError(AppException):
    def __init__(self, message: Optional[str] = None, resource: Optional[Any] = None):
        super().__init__(
            message=f"Not Found Error. Resource: {resource}",
            status_code=404,
            error_code="NOT_FOUND",
            details={"message": "Required resource is not found"}
        )

class AppointmentNotFound(AppException):
    def __init__(self, appointment_id: Any, message: Optional[str] = None):
        super().__init__(
            message=message or f"Appointment id with {appointment_id} not found",
            status_code=404,
            error_code="NOT_FOUND",
            details={"resource": "appointment_id", "resource_id": str(appointment_id)}
        )

class AppointmentAlreadyExists(AppException):
    def __init__(self, appointment_id: Optional[Any] = None, message: Optional[str] = None):
        super().__init__(
            message=message or f"Appointment already exists",
            status_code=409,
            error_code="ALREADY EXISTS",
            details={"resource": F"{appointment_id} already Exists"}
        )

class InvalidAge(AppException):
    def __init__(self, age):
        super().__init__(
            message=f"Invalid Age Entered. Age = {age}",
            status_code=400,
            error_code="INVALID_AGE",
            details={
                "message": "Age should be greater than 1"
            }
        )

class InvalidAppointmentTimeOrDate(AppException):
    def __init__(self, time_or_date: Any):
        super().__init__(
            message=f"Invalid Date or Time Entered. Input = {time_or_date}",
            status_code=400,
            error_code="INVALID_TIME_OR_ERROR",
            details={
                "time or date": time_or_date,
                "message": "Invalide Time or Date Entered might be in past"
            }
        )

class AlreadyBooked(AppException):
    def __init__(self, slot: Any):
        super().__init__(
            message="Slot Already Booked. Look for other slots",
            status_code=409,
            error_code="SLOT_ALREADY_EXISTS",
            details={
                "Chosen Slot": slot
            }
        )

class InvalidConsultationFee(AppException):
    def __init__(self, consultation_fee: Decimal):
        super().__init__(
            message="Invalid Consulation Fee Entered",
            status_code=400,
            error_code="INVALID_CONSULTATION_FEE",
            details={
                "Entered Consultation Fee": consultation_fee
            }
        )