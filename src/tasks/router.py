# this file Contains API endpoints

from fastapi import APIRouter,Depends,status
from src.tasks import controller
from src.tasks.dtos import TaskSchema,TaskResponseSchema
from src.utils.db import get_db
from typing import List
from sqlalchemy.orm import Session
from src.utils.helper import is_authenticated
from src.user.model import UserModel

# db is of type session

task_routes=APIRouter(prefix="/tasks")

# Route for adding task in DB

@task_routes.post("/create",response_model=TaskResponseSchema,status_code=status.HTTP_200_OK)
def create_task(body:TaskSchema,db:Session = Depends(get_db),user=Depends(is_authenticated)):
    print(user)
    return controller.create_task(body,db,user)

# Route for fetching all task

@task_routes.get("/read",response_model=list[TaskResponseSchema],status_code=status.HTTP_200_OK)
def read_task(db=Depends(get_db)):
    return controller.get_data(db,user=UserModel)


# Route for fetching specific detail

@task_routes.get("/read/{task_id}",response_model=TaskResponseSchema,status_code=status.HTTP_200_OK)
def get_one_task(db:Session=Depends(get_db),task_id=int,user=Depends(is_authenticated)):
    return controller.get_one_task(db,task_id)

# update task

@task_routes.put("/update_task/{task_id}",response_model=TaskResponseSchema,status_code=status.HTTP_201_CREATED)
def update_task(body:TaskSchema,task_id:int,db:Session=Depends(get_db),user=Depends(is_authenticated)):
    return controller.update_task(body,task_id,db)

# update particular Task

@task_routes.put("/update_field/{task_id}",response_model=TaskResponseSchema)
def update_task(body:TaskSchema,task_id:int,db:Session=Depends(get_db),user=Depends(is_authenticated)):
    return controller.update_task(body,task_id,db)

#delete task

@task_routes.delete("/delete_task/{task_id}",response_model=None,status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id=int,db:Session=Depends(get_db),user=Depends(is_authenticated)):
    return controller.delete_task(task_id,db)
