from pydantic import BaseModel,Field

class CourseCreate(BaseModel):
    name: str = Field(nullable = False)
    credits: int = Field(gt=0)
    

class CourseResponse(CourseCreate):
    id: int

    class Config:
        orm_mode = True