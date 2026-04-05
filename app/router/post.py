from fastapi import FastAPI,Depends,HTTPException,status,Depends,APIRouter
from .. import models,schemas,oauth
from sqlalchemy import func
from ..database import get_db
from sqlalchemy.orm import Session
from typing import List,Optional
import psycopg
from psycopg.rows import dict_row
router = APIRouter(
    prefix = "/sqlalchemy" ,
    tags=['Posts']
)
  
# ,limit : int=10,skip:int=0,search: Optional[str]= ""

#
@router.get("/",response_model= List[schemas.VotedPost])
def test_post(db:Session = Depends(get_db),get_current_user:int = Depends(oauth.get_current_user)):
    posts = db.query(models.Post).filter(models.Post.users_id == get_current_user.id).all()


    results = db.query(models.Post,func.count(models.Vote.post_id).label("votes")).join(models.Vote,models.Vote.post_id == models.Post.id,isouter=True).group_by(models.Post.id).all()

   
    return results


 
 
@router.post("/",status_code = status.HTTP_201_CREATED,response_model=schemas.PostResponse)
def post_post(post: schemas.CreatePost, db:Session = Depends(get_db),get_current_user:int = Depends(oauth.get_current_user)):
    post_data = post.dict()
    print(get_current_user)
    new_post= models.Post(users_id = get_current_user.id,**post_data)

    #  the two ** is used for unpacking in your data base. this is what i have beenn abke to do
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

 
@router.get("/{id}",response_model=schemas.PostResponse)
def get_by_id(id: int,db:Session = Depends(get_db),get_current_user:int = Depends(oauth.get_current_user)):
    post = db.query(models.Post).filter(models.Post.users_id== get_current_user.id).all()
    
    if post == None:
        raise HTTPException(status_code = 404,detail = "the post witht he {id} is not found")
    return post
@router.delete("/{id}") 
def del_post(id : int,db:Session = Depends(get_db),current_user:int = Depends(oauth.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id==id)
    post = post_query.first() 
    if post== None:
        raise HTTPException(status_code = 404,detail = f"the post witht he {id} is not found")
    if post.users_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not Authorized to delete")
    db.delete(post,synchronize_session=False)
    db.commit()
    return{"statas" : "Delete successful"}
@router.put("/{id}",response_model=schemas.PostResponse)
def udate_post(id : int, post  : schemas.PostBase, db:Session = Depends(get_db),current_user:int = Depends(oauth.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id==id)
    posts = post_query.first()
    if posts == None:
        raise HTTPException(status_code = 404,detail = f"the post witht he {id} is not found")
    if posts.users_id != current_user.id:
        raise HTTPException(status_code=status.HTPP_403_FORBIDDEN,detail="Not Authorized to delete")
    post_query.update(post.dict(exclude_unset=True),synchronize_session=False)
    db.commit()
    return post_query.first()


