from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from DataBase.db import get_db
import DataBase.db_model as db_model
from DataBase.schemas import StudentUpdate

router = APIRouter(prefix="/students")

@router.put("/{id}")
def update_student(id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    db_student = db.query(db_model.Student).filter(db_model.Student.id == id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")
    update_data = student.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student
