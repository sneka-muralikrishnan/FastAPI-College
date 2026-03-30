from pydantic import BaseModel,Field

class TeacherCreate(BaseModel):
    name: str = Field(nullable = False)
    subject: str

class StudentResponse(TeacherCreate):
    id: int

    class Config:
        orm_mode = True