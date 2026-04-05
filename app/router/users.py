from fastapi import FastAPI,Depends,HTTPException,status,Depends,APIRouter
from .. import models,schemas,utils
from ..database import get_db
from sqlalchemy.orm import Session

# from typing import List
router = APIRouter(
    prefix = "/users",
    tags = ['Users']
)




@router.post("/",status_code= status.HTTP_201_CREATED,response_model=schemas.Username)

def create_user(user:schemas.UserCreate, db:Session = Depends(get_db)):
    # hash the password -user.password
    hashed_password= utils.hash(user.password)
    
    new_users = user.dict()

    new_users['password'] = hashed_password
    new_users = models.User(**new_users)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    return new_users
      
@router.get("/{id}",response_model=schemas.Username)
def get_user_by_id(id:int, db:Session = Depends(get_db)):
    get_user = db.query(models.User).filter(models.User.id == id).first()
    if not get_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"The id {id} is not found")
    return get_user
