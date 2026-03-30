from sqlalchemy import Column,String,Integer
from database import Base

class Teacher(Base):
    __tablename__="teachers"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String,nullable=False)
    subject = Column(String)