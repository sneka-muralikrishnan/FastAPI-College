from sqlalchemy.orm import Session
from models.student import Student

def create(db:Session,data):
    obj= Student(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all(db:Session):
    return db.query(Student).all()

def get_one(db:Session,id:int):
    return db.query(Student).filter(Student.id == id).first()

def delete(db:Session,id:int):
    obj=get_one(db,id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj
