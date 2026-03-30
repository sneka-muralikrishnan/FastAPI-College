from fastapi import FastAPI
from database import Base,engine
from routers import student_router,course_router,teacher_router,enrollment_router

Base.metadata.create_all(bind= engine)

app= FastAPI()

app.include_router(student_router.student_router)
app.include_router(course_router.course_router)
app.include_router(teacher_router.teacher_router)
app.include_router(enrollment_router.enrollment_router)

@app.get('/')
def root():
    return {"message":"Hello World"}

# @app.post('/create student')
# def createStudent(student:StudentCreate):
#     return{"message":f"Student {student.name} is created"}