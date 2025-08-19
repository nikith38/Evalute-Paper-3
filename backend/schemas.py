from sqlalchemy import Column,Integer,String,Boolean
from db import Base
#Users: id, username, email, password, age, weight, height, goals

class User_db(Base):
    __tablename__="User_db"
    id=Column(Integer,primary_key=True)
    username=Column(String)
    email=Column(String)
    password=Column(String)
    age=Column(Integer)
    weight=Column(Integer)
    height=Column(Integer)
    goals=Column(String)
