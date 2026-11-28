import os 
import jwt
import bcrypt
from dotenv import load_dotenv
from fastapi.security import HTTPBearer
from fastapi import APIRouter,Depends,HTTPException
from schemas import UserRegister
from repository import create_user,get_user_by_username
load_dotenv()
router=APIRouter()
security=HTTPBearer()
SECRET_KEY=os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set")
def hash_password(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )
def verify_password(password,password_hash):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8")
    )
def create_token(user_id,username,role):
    payload={
        "user_id":user_id,
        "username":username,
        "role":role
    }
    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )
@router.get("/")
def main_page():
    return{
        "message":"This is home page "
    }
@router.post("/register")
def register_user(user:UserRegister):
    existing_user=get_user_by_username(user.username)
    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )
    password_hash=hash_password(user.password)
    user_id=create_user(
        user.username,
        password_hash
    )
    return{
        "message":"user registered successfully",
        "user_id":user_id
    }
@router.post("/login")
def login_user(user:UserRegister):
    stored_user=get_user_by_username(user.username)
    if not stored_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )
    user_id,username,password_hash,role=stored_user
    if not verify_password(user.password,password_hash):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )
    token=create_token(
        user_id,
        username,
        role
    )
    return{
        "access_token":token,
        "token_type":"bearer"
    }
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
def get_current_user(payload=Depends(verify_token)):
    return payload