from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from DataBase.db import get_db
import DataBase.db_model as db_model

router = APIRouter(prefix="/students")

@router.delete("/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(db_model.Student).filter(db_model.Student.id == id).first()
    if not student:
        return HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully", "Student": student}