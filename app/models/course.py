from sqlalchemy import Column,String,Integer
from database import Base

class Course(Base):
    __tablename__="courses"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String,nullable=False)
    credits = Column(Integer)