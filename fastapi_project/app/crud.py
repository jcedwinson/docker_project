from sqlalchemy.orm import Session
from . import models, schemas

def get_teachers(db: Session):
    return db.query(models.Teacher).all()

def get_teacher(db: Session, teacher_id: int):
    return db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()

def create_teacher(db: Session, teacher: schemas.TeacherCreate):
    new_teacher = models.Teacher(**teacher.dict())
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher

def update_teacher(db: Session, teacher_id: int, teacher: schemas.TeacherUpdate):
    existing = get_teacher(db, teacher_id)
    if existing:
        for key, value in teacher.dict().items():
            setattr(existing, key, value)
        db.commit()
        db.refresh(existing)
    return existing

def delete_teacher(db: Session, teacher_id: int):
    existing = get_teacher(db, teacher_id)
    if existing:
        db.delete(existing)
        db.commit()
    return existing
