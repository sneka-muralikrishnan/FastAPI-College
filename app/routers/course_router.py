from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schema.course import CourseCreate
from services import course_service

course_router = APIRouter(prefix="/courses",tags=["Courses"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@course_router.post("/")
def create(data: CourseCreate,db:Session = Depends(get_db)):
    return course_service.create(db,data)

@course_router.get("/")
def get_all(db:Session = Depends(get_db)):
    return course_service.get_all(db)

@course_router.get("/credits/{credits}")
def get_by_credit(credits:int,db:Session = Depends(get_db)):
    return course_service.get_by_credits(db,credits)