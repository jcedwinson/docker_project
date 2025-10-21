from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import SessionLocal

router = APIRouter(prefix="/teachers", tags=["Teachers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.TeacherResponse)
def create_teacher(teacher: schemas.TeacherCreate, db: Session = Depends(get_db)):
    return crud.create_teacher(db, teacher)

@router.get("/", response_model=list[schemas.TeacherResponse])
def read_teachers(db: Session = Depends(get_db)):
    return crud.get_teachers(db)

@router.get("/{teacher_id}", response_model=schemas.TeacherResponse)
def read_teacher(teacher_id: int, db: Session = Depends(get_db)):
    teacher = crud.get_teacher(db, teacher_id)
    if not teacher:
        raise HTTPException(404, "Teacher not found")
    return teacher

@router.put("/{teacher_id}", response_model=schemas.TeacherResponse)
def update_teacher(teacher_id: int, teacher: schemas.TeacherUpdate, db: Session = Depends(get_db)):
    updated = crud.update_teacher(db, teacher_id, teacher)
    if not updated:
        raise HTTPException(404, "Teacher not found")
    return updated

@router.delete("/{teacher_id}")
def delete_teacher(teacher_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_teacher(db, teacher_id)
    if not deleted:
        raise HTTPException(404, "Teacher not found")
    return {"message": "Teacher deleted successfully"}
