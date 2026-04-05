from pydantic import BaseModel,EmailStr,conint,Field
from typing import Optional,Literal
from datetime import date,datetime 
import time
# class Post(BaseModel):
#     id: Optional[int] = None
#     title : str
#     content : str
#     published: bool = True
#     created_at: Optional[date] = None

class PostBase(BaseModel):
    id: Optional[int] = None
    title : str
    content : str
    published: bool = True
    created_at: Optional[date] = None

class UserCreate(BaseModel):
    email: EmailStr
    password : str

class Username(BaseModel):
    id: int
    email: EmailStr
    created_at : datetime
    model_config = {"from_attributes": True}   


class UserLogin(BaseModel):
    email: EmailStr
    password : str
    model_config = {"from_attributes": True}
class CreatePost(PostBase):
    
    pass

class PostResponse(BaseModel):
    
    title : str
    content : str
    published : bool
    users_id : int 
    
    owner: Username

    
    model_config = {"from_attributes": True}  
 

class Votes(BaseModel):
   post_id : int
   dir: int = Field(le=1)
   user_id : Optional[int] = None    

# class UpdatePost(Postbase):
    
#     published : bool


class VotedPost(BaseModel):
    Post: PostResponse
    votes: int
    
    model_config = {"from_attributes": True} 

class TokenData(BaseModel):
    id: Optional[int] = None
