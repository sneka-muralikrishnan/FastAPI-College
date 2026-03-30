from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schema.enrollment import EnrollmentCreate
from services import enrollment_service

enrollment_router = APIRouter(prefix="/enrollments",tags=["Enrollments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@enrollment_router.post("/")
def create(data: EnrollmentCreate,db:Session = Depends(get_db)):
    return enrollment_service.create(db,data)

@enrollment_router.get("/")
def get_all(db:Session = Depends(get_db)):
    return enrollment_service.get_all(db)

@enrollment_router.get("/student/{id}")
def get_by_credit(id:int,db:Session = Depends(get_db)):
    return enrollment_service.get_by_student(db,id)