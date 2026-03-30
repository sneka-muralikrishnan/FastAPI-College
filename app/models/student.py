from sqlalchemy import Column,String,Integer
from database import Base

class Student(Base):
    __tablename__="students"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String,nullable=False)
    age = Column(Integer)
    email = Column(String,unique=True)