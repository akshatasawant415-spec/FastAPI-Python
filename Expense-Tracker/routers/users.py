from fastapi import APIRouter,HTTPException
from auth import hash_password,verify_password
import bcrypt
from user_repository import create_user,get_user_by_username
from schemas import UserCreate
router=APIRouter()
@router.post("/Register")
def register_user(user:UserCreate):
    user_id=create_user(
        user.username,
        hash_password(
           user.password
    )
   )
    return{
        "message":"registration successful",
        "user_id":user_id
    }
@router.post("/login")
def login_user(user:UserCreate):
    db_user=get_user_by_username(
        user.username
    )
    if db_user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    is_correct=verify_password(
        user.password,
        db_user[2] 
    )
    if is_correct is False:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )
    return{
        "Message":"Login successful"
    }
