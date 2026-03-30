from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schema.student import StudentCreate
from services import student_service

student_router = APIRouter(prefix="/students",tags=["Students"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@student_router.post("/")
def create(data: StudentCreate,db:Session = Depends(get_db)):
    return student_service.create(db,data)

@student_router.get("/")
def get_all(db:Session = Depends(get_db)):
    return student_service.get_all(db)
    
@student_router.get("/{id}")
def get_one(id:int,db:Session = Depends(get_db)):
    return student_service.get_one(db,id)

@student_router.delete("/{id}")
def get_one(id:int,db:Session = Depends(get_db)):
    return student_service.delete(db,id)