# This file contain Validation model :
# it validates the data coming from API 

from pydantic import BaseModel

class TaskSchema(BaseModel):
    
    title : str
    description : str
    is_completed : bool = False 
# Production ready approach : create response Schema
# In TaskResponse model those fields are defined which we want to show up
class TaskResponseSchema(BaseModel):
    
    id:int
    title : str
    description:str
    is_completed:bool
    user_id: int | None = 0
      
