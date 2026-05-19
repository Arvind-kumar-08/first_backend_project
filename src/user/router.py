from fastapi import APIRouter,Depends,status,Request
from sqlalchemy.orm import session
from src.user.dtos import UserSchema
from src.utils.db import get_db
from src.user import controller
from src.user.dtos import UserResponseSchema,UserSchema,LoginSchema

user_routes =APIRouter(prefix="/user")
#route for registering User
@user_routes.post("/register",response_model=UserResponseSchema,status_code=status.HTTP_201_CREATED)
def register(body:UserSchema,db=Depends(get_db)):
    return controller.register(body,db)

#route for registering User
@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login(body:LoginSchema,db:session=Depends(get_db)):
    return controller.login_user(body,db)


@user_routes.get("/is_auth",status_code=status.HTTP_200_OK,response_model= UserResponseSchema)
def is_auth(request:Request,db:session=Depends(get_db)):
    return controller.is_authenticated(request,db)





