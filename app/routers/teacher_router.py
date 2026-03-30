from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schema.teacher import TeacherCreate
from services import teacher_service

teacher_router = APIRouter(prefix="/teachers",tags=["Teachers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@teacher_router.post("/")
def create(data: TeacherCreate,db:Session = Depends(get_db)):
    return teacher_service.create(db,data)

@teacher_router.get("/")
def get_all(db:Session = Depends(get_db)):
    return teacher_service.get_all(db)

@teacher_router.get("/subject/{sub}")
def get_by_subject(sub:str,db:Session = Depends(get_db)):
    return teacher_service.get_by_subject(db,sub)

@teacher_router.delete("/{id}")
def get_one(id:int,db:Session = Depends(get_db)):
    return teacher_service.delete(db,id)