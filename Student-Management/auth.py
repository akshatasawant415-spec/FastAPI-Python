import os
import jwt
from dotenv import load_dotenv
from fastapi.security import HTTPBearer
from fastapi import APIRouter,Depends,HTTPException
load_dotenv()
router=APIRouter()
security=HTTPBearer()
SECRET_KEY =os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set")
def verify_token(credentials=Depends(security)):
   token=credentials.credentials
   try:
         payload=jwt.decode(
         token,
         SECRET_KEY,
         algorithms=["HS256"]
         )
         return payload
   except jwt.InvalidTokenError:
         raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
         )
def verify_admin(payload=Depends(verify_token)):
   if payload["role"]!="admin":
      raise HTTPException(
         status_code=403,
         detail="Admin access required"
      )
   return payload
def get_current_user(payload=Depends(verify_token)):
    return payload
