from fastapi import Depends,APIRouter,HTTPException,status,Response
from sqlalchemy.orm import Session
from .. import models,schemas,utils,oauth
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from ..database import get_db
router = APIRouter (
    prefix = "/login",
    tags = ['Authentication']
)

@router.post("/")
def login_user(user: OAuth2PasswordRequestForm = Depends() , db:Session = Depends(get_db)):
    user_log = db.query(models.User).filter(models.User.email == user.username).first()
    if not user_log:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Invalid Credentials")
    verified = utils.unhash(user.password,user_log.password)
    if not verified:
        raise HTTPException(status.HTTP_403_FORBIDDEN ,detail=f"Invalid credentials")
    #create a token 
    access_token = oauth.create_access_token(data={"user_id":user_log.id})
    # return token 
    print(access_token)
    return{"token": access_token,"token_type":"bearer"}

    
