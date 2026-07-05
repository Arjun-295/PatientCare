from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud.slot as slot_crud
from db import get_db

router = APIRouter(tags=["slots"])

@router.get("/available-slots")
def get_available_slots(db: Session = Depends(get_db)):
    slots = slot_crud.available_slots(db)
    return {"slots": slots}

@router.get("/slots")
def get_all_slots(doctor_id: int | None = None, db: Session = Depends(get_db)):
    slots = slot_crud.get_all_slots(db, doctor_id)
    return {"slots": slots}