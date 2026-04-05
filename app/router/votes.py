from fastapi import Depends,HTTPException,status,Depends,APIRouter
from .. import models,schemas,oauth
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/votes",
    tags= ['Votes'] 
)

@router.post("/",status_code=status.HTTP_201_CREATED)
def vote(vote:schemas.Votes,db:Session = Depends(get_db),get_current_user: int = Depends(oauth.get_current_user)):
    check = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not check:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    voted=db.query(models.Vote).filter(models.Vote.user_id == get_current_user.id,models.Vote.post_id == vote.post_id)
    found_vote = voted.first()
    if (vote.dir == 1):
        if found_vote:
           raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail= f"user {get_current_user} already liked this post")
        new_vote = models.Vote(post_id = vote.post_id,user_id =get_current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "successfully liked this post"}
        
    else:
         
        if not found_vote:
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="you have not liked this post yet")
        voted.delete(synchronize_session=False)
        db.commit()
        return {"message" :"Successfully deleted your like for this post"}


       
       


        