from pydantic import BaseModel,Field
class ExpenseCreate(BaseModel):
    title:str=Field(min_length=2,max_length=20)
    amount:int=Field(le=100000)
    category:str=Field(min_length=2,max_length=20)
class UserCreate(BaseModel):
    username:str=Field(min_length=3,max_length=20)
    password:str=Field(min_length=3,max_length=20)