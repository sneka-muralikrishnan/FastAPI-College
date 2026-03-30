from pydantic import BaseModel,Field

class EnrollmentCreate(BaseModel):
    student_id:int
    course_id:int

class EnrollmentResponse(EnrollmentCreate):
    id: int

    class Config:
        orm_mode = True