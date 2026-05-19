from fastapi import Request,HTTPException,status,Depends
from src.utils.settings import settings
from sqlalchemy.orm import Session
import jwt
from jwt.exceptions import InvalidTokenError
from src.user.model import UserModel
from src.utils.db import get_db
from datetime import datetime


def is_authenticated(request:Request,db:Session=Depends(get_db)):
    try:
        token=request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are unauthorized")

        token=token.split(" ")[-1]
        data=jwt.decode(token,key=settings.SECRET_KEY,algorithms=settings.ALGORITHM)
        user_id=data.get("_id")
        exp_time=int(data.get("exp"))
        current_time=datetime.now().timestamp()
        if current_time>exp_time:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are unauthorized")
        user=db.query(UserModel).filter(UserModel.id==user_id).first()
        if not user:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are unauthorized")
            

        return user
    except InvalidTokenError:
         HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are unauthorized")