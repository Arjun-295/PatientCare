# Patient Appointment Booking Engine 🏥

A robust, production-ready REST API built with **FastAPI**, **SQLAlchemy**, and **MySQL** for managing doctors, available slots, and patient appointments. 

This system features a highly concurrent transactional booking engine using database row-level locking (`with_for_update`) to prevent double-booking of doctors' time slots.

## 🚀 Features

### 👨‍⚕️ Doctor & Availability Management
- **Add Doctors:** Register new doctors with their department and specialization.
- **Filter Doctors:** Search for doctors based on their specialization and department.
- **Generate Slots:** Automatically generate 30-minute interval slots from 9:00 AM to 5:00 PM for any doctor on a specific date.
- **View Availability:** Check exactly which slots are currently `AVAILABLE` for booking.

### 📅 Transactional Booking Engine
- **Secure Booking:** Patients can book an appointment by selecting a `doctor_id` and an available `slot_id`.
- **Double-Booking Prevention:** Utilizes strict MySQL row-level locking. If two patients attempt to book the exact same slot at the exact same millisecond, the database queues the requests and ensures only one succeeds, rejecting the other with a `409 Conflict`.
- **Relationship Validation:** Prevents patients from maliciously booking a slot that belongs to a different doctor.

### 🔄 Appointment Lifecycle
- **Doctor Controls:** Doctors can manage their appointments and update statuses (e.g., to `Attended` or `CANCELLED`).
- **Automated Reversion:** If an appointment is cancelled, the system automatically frees up the associated time slot, immediately making it `AVAILABLE` for other patients to book.

## 🛠️ Technology Stack
- **Framework:** FastAPI
- **ORM:** SQLAlchemy 2.0
- **Database:** MySQL
- **Data Validation:** Pydantic
- **Package Manager:** `uv`

## ⚙️ Setup & Installation

1. **Clone the repository** and navigate to the project directory.

2. **Install dependencies** using `uv` (or `pip`):
   ```bash
   uv sync
   ```

3. **Database Configuration**:
   Ensure you have a MySQL server running locally. The database configuration is set in `db.py`:
   ```python
   engine = create_engine(url="mysql+mysqldb://root:root@localhost/health_appointment")
   ```
   *Note: SQLAlchemy will automatically create all the necessary tables for you upon startup!*

4. **Run the Application**:
   Start the Uvicorn development server:
   ```bash
   uv run python -m uvicorn main:app --reload
   ```

5. **Access the API Documentation**:
   Navigate to `http://127.0.0.1:8000/docs` in your browser to interact with the interactive Swagger UI.

## 🔗 API Endpoints Overview

### Doctors (`/doctors`)
- `GET /doctors` - List doctors (supports filtering)
- `POST /doctors` - Create a new doctor
- `GET /doctors/{doctor_id}/slots` - Get available slots for a doctor
- `POST /doctors/{doctor_id}/slots` - Generate daily slots for a doctor
- `PATCH /doctors/appointments/{id}/status` - Update the status of an appointment
- `PATCH /doctors/appointments/{id}` - Modify appointment details

### Appointments (`/appointments`)
- `GET /appointments` - List all appointments (optionally filter by patient)
- `POST /appointments` - Book a new appointment
- `DELETE /appointments/{id}` - Delete an appointment

### Slots (`/slots`)
- `GET /slots` - View all generated slots
- `GET /available-slots` - View only available slots
