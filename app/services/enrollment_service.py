from sqlalchemy.orm import Session
from models.enrollment import Enrollment

def create(db:Session,data):
    obj= Enrollment(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all(db:Session):
    return db.query(Enrollment).all()

def get_by_student(db:Session,student_id:int):
    return db.query(Enrollment).filter(Enrollment.student_id == student_id).all()

