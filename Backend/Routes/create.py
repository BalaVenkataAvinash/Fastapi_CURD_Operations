from fastapi import APIRouter, Depends, HTTPException
from pydantic import EmailStr
from sqlalchemy.orm import Session
from DataBase.db import get_db
import DataBase.db_model as db_model
from DataBase.schemas import Student

router = APIRouter(prefix="/students")


@router.post("/", response_model=Student)
def add_student(name: str, age: int, course: str, email: EmailStr, db: Session = Depends(get_db)):
    new_student = db_model.Student(name=name, age=age, course=course, email=email)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    if new_student:
        return new_student
    raise HTTPException(status_code=400, detail="Failed to add student")