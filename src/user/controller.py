from src.user.dtos import UserSchema,LoginSchema
from sqlalchemy.orm import Session
from src.user.model import UserModel
from fastapi import HTTPException,status,Request
from pwdlib import PasswordHash
from src.utils.settings import settings
import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime,timedelta



password_hash = PasswordHash.recommended()

# Hash Password
def get_password_hash(password):
    return password_hash.hash(password)
# Verify password
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


# Registering user
def register(body:UserSchema,db:Session):
    # username Validation
    is_user=db.query(UserModel).filter(UserModel.username==body.username).first()
    if is_user:
        raise HTTPException(400,detail="Username already exist")
    # Email Validation
    is_user=db.query(UserModel).filter(UserModel.email==body.email).first()
    if is_user:
        raise HTTPException(400,detail="Email already exist")
    
    hash_password=get_password_hash(body.password)
    #User ka ek  object create krenge
    new_user=UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email,
    )  
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

# Creating Login API 
def login_user(body:LoginSchema,db:Session):
    user=db.query(UserModel).filter(UserModel.username==body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="you entered wrong username")
    if not verify_password(body.password,user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You entered wrong password")
       
    exp_time=datetime.now()+timedelta(minutes=settings.EXP_TIME) 
    token=jwt.encode({"_id":user.id,"exp":exp_time.timestamp()},key=settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    

    return {"token":token}
# Validating Token
def is_authenticated(request:Request,db:Session):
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
         
        

         
         