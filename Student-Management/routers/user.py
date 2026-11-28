from fastapi import APIRouter, HTTPException,Depends
router=APIRouter()
import bcrypt
import jwt
from datetime import datetime,timedelta,timezone
from auth import SECRET_KEY,verify_admin
from schemas import RegisterUser
from repository import get_user_by_username,create_user
@router.post("/register",status_code=201)
def register_user(user:RegisterUser):
   hashed_password=bcrypt.hashpw(
      user.password.encode("utf-8"),
      bcrypt.gensalt()
   )
   result=create_user(
      user.username,
      hashed_password
   )
   if result=="Duplicate":
      raise HTTPException(
         status_code=409,
         detail="Username already exists"
      )
   if result == "Error":
      raise HTTPException(
         status_code=500,
         detail="Failed to create user"
      )
   return{
      "message":"Username and password inserted successfully!"
   }
@router.post("/Login")
def login_user(user:RegisterUser):
   stored_user=get_user_by_username(user.username)
   if stored_user is None:
      raise HTTPException(
         status_code=401,
         detail="Invalid username or password"
      )
   password_match=bcrypt.checkpw(
      user.password.encode("utf-8"),
      stored_user[2].encode("utf-8")
   )
   if password_match:
      payload={
         "user_id":stored_user[0],
         "username":stored_user[1],
         "role":stored_user[3],
         "exp":datetime.now(timezone.utc)+timedelta(minutes=30)
      }
      print(payload)
      token=jwt.encode(
         payload,
         SECRET_KEY,
         algorithm="HS256"
      )
      return{
         "message":"Login Successful",
         "token":token
      }
   else:
      return{
         "message":"Invalid password"
      }
@router.get("/admin")
def admin_route(payload=Depends(verify_admin)):
   return{
      "message":"Welcome Admin",
      "user":payload
   }