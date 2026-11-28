from pydantic import BaseModel,Field
class UserRegister(BaseModel):
    username:str=Field(min_length=2,max_length=20)
    password:str=Field(min_length=8)
class TaskCreate(BaseModel):
    title:str=Field(min_length=3,max_length=20)
    description:str=Field(max_length=50)
class TaskUpdate(BaseModel):
    title:str=Field(min_length=3,max_length=20)
    description:str=Field(max_length=50)
    completed:bool