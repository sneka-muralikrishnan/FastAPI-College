from pydantic import BaseModel,Field

class StudentCreate(BaseModel):
    name: str = Field(nullable = False)
    age: int = Field(gt=0)
    email: str

class StudentResponse(StudentCreate):
    id: int

    class Config:
        orm_mode = True