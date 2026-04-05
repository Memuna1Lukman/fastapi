# from pydantic import BaseModel
# from typing import Optional,List,
# from uuid import UUID,uuid4
# from enum import Enum
from sqlalchemy import Column,Integer,String,Boolean,text,TIMESTAMP,ForeignKey
from .database import Base
from sqlalchemy.sql.expression import true
from sqlalchemy.orm import relationship



class Post(Base):
    __tablename__ = "postse"


    id = Column(Integer,primary_key = True,nullable=False)
    title = Column(String,nullable = False)
    content = Column(String,nullable = False)
    published = Column(Boolean,server_default = 'TRUE' ,nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    users_id = Column(Integer,ForeignKey("user.id",ondelete='CASCADE'),nullable=False)
    owner= relationship("User")
    phone = Column(String,nullable = False)
class User(Base):
    __tablename__ = "user"
    id = Column(Integer,primary_key = True,nullable=False)
    email = Column(String,nullable=False,unique=True)
    password = Column(String,nullable = False) 
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))


class Vote(Base):
    __tablename__ = "votes"


    user_id = Column(Integer,ForeignKey("user.id",ondelete='CASCADE'),primary_key=True)
    post_id = Column(Integer,ForeignKey("postse.id",ondelete='CASCADE'),primary_key=True)


