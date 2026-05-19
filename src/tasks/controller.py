# This file performs CRUD operations 

from src.tasks.dtos import TaskSchema
from sqlalchemy.orm  import session
from src.tasks.model import TaskModel
from fastapi import HTTPException
from src.utils.helper import is_authenticated
from src.user.model import UserModel
# Creating  new data using API 
def create_task(body:TaskSchema,db:session,user:UserModel):
    data = body.model_dump()
    new_task = TaskModel(title=data["title"],
                         description=data["description"],
                         is_completed=data["is_completed"],
                         user_id = user.id)
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task
# Reading data from database
def get_data(db:session,user:UserModel):
    task=db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    return task

# Reading specific task 
def get_one_task(db:session,task_id:int):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(
            status_code=404,detail="task id is missing"
        )
    return one_task

# updating Tasks
def update_task(body:TaskSchema,task_id:int,db:session,user:UserModel):
    one_task:TaskModel=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail="task id is missing")
    
    
    if one_task.user_id != user.id:
        raise HTTPException(404,detail="You are not allowed to update this ")



    one_task.title = body.title
    one_task.description = body.description
    one_task.is_completed = body.is_completed

    db.add(one_task)
    db.commit()
    db.refresh(one_task)

    return one_task
    
#updating particular field
def update_task(body:TaskSchema,task_id:int,db:session):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail="task id is missing")
    
    body=body.model_dump()
    for field,value in body.items():
        setattr(one_task,field,value)

    db.add(one_task)
    db.commit()
    db.refresh(one_task)
    return one_task
    
#delete task
def delete_task(task_id:int,db:session):
    one_task= db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404,detail="task id is missing")
    
    db.delete(one_task)
    db.commit()
    return None