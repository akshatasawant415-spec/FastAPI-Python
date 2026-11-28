from pydantic import BaseModel,Field
from typing import Literal
class Student(BaseModel):
    name:str=Field(min_length=2,max_length=20)
    age:int = Field(gt=0,le=80)
    course:Literal["101","102","103"]
class StudentResponse(BaseModel):
    name:str=Field(min_length=2,max_length=20)
    age:int= Field(gt=0,le=80)
    course:Literal["101","102","103"]
class RegisterUser(BaseModel):
    username:str=Field(min_length=3,max_length=20)
    password:str=Field(min_length=8)