from sqlalchemy import Column,String,Integer,ForeignKey
from database import Base

class Enrollment(Base):
    __tablename__="enrollments"

    id = Column(Integer,primary_key=True,autoincrement=True)
    student_id = Column(Integer,ForeignKey("students.id"))
    course_id = Column(Integer,ForeignKey("courses.id"))
    