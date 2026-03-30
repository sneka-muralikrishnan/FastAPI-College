from sqlalchemy.orm import Session
from models.course import Course

def create(db:Session,data):
    obj= Course(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all(db:Session):
    return db.query(Course).all()

def get_by_credits(db:Session,credits:int):
    return db.query(Course).filter(Course.credits == credits).all()

