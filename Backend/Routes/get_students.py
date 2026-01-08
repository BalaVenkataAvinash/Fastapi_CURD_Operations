from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from DataBase.db import get_db
import DataBase.db_model as db_model
from DataBase.schemas import Student

router = APIRouter(prefix="/students")

@router.get("", response_model=list[Student])
def get_students(db: Session = Depends(get_db)):
    students = db.query(db_model.Student).all()
    if students:
        return students
    raise HTTPException(status_code=404, detail="No students found")

@router.get("/{id}", response_model=Student)
def get_student_by_id(id: int, db: Session = Depends(get_db)):
    student = db.query(db_model.Student).filter(db_model.Student.id == id).first()
    if student:
        return student
    raise HTTPException(status_code=404, detail="Student not found")