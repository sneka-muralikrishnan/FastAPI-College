from sqlalchemy.orm import Session
from models.teacher import Teacher

def create(db:Session,data):
    obj= Teacher(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all(db:Session):
    return db.query(Teacher).all()

def get_one(db:Session,id:int):
    return db.query(Teacher).filter(Teacher.id == id).first()

def get_by_subject(db:Session,subject:int):
    return db.query(Teacher).filter(Teacher.subject == subject).all()

def delete(db:Session,id:int):
    obj=get_one(db,id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj

