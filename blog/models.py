#this file is for making tables and defining every fields in the table ... in the databse
from sqlalchemy import Column,Integer,String,ForeignKey
from .database import Base   
from sqlalchemy.orm import relationship

class Blog(Base):
    __tablename__ = 'blogs'
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    body = Column(String)   
    user_id = Column(Integer,ForeignKey('users.id'))

    creator = relationship("User",back_populates="blogs")#Used to have relation betn Blog and User model 
    #creator is just a variable name | back_populates="blogs"-->This connects BOTH sides of the relationship
class User(Base):
    __tablename__='users'
    id = Column(Integer,primary_key=True,index=True)
    name=Column(String)
    email=Column(String)
    password=Column(String)

    blogs = relationship("Blog",back_populates="creator")