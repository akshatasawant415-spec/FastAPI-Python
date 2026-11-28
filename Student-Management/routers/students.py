from fastapi import APIRouter,Depends,HTTPException
router=APIRouter()
from schemas import Student,StudentResponse
from repository import get_all_students
from routers.services import create_student_service,update_student_service,delete_student_service
from auth import verify_token,get_current_user
from dotenv import load_dotenv
load_dotenv()    
@router.get("/")
def home():
   return {
      "message":"Welcome to home page "
   }
@router.get("/students",response_model=list[StudentResponse])
def get_students(payload=Depends(verify_token)):
    rows=get_all_students()
    student_list=[] 
    for row in rows:
        stud_dict={
            "name":row[1],
            "age":row[2],
            "course":row[3]
        }
        student_list.append(stud_dict)
    return student_list

@router.post("/students",status_code=201)
def post_student(student:Student):
   success=create_student_service(student)
   if not success:
       raise HTTPException(
           status_code=500,
           detail="Failed to create student"
       )
   return{
    "message":"Student added",
    "name":student.name,
    "age":student.age,
    "course":student.course
   }
@router.put("/students/{id}")
def update_student(id,student:Student):
   row_affected=update_student_service(id,student)
   return{
      "message":"Student updated",
      "name":student.name,
      "age":student.age,
      "course":student.course
   }
@router.delete("/students/{id}")
def delete_student(id):
   delete_student_service(id)
   return{
      "message":"Student deleted",
   }  
@router.get("/protected")
def protected_route(payload=Depends(verify_token)):
      return{
      "message":"You have accessed the protected route ",
      "payload":payload
      }
@router.get("/test-error")
def test_error():
    return 10/0
def say_hello():
    return "Hello from dependency"
@router.get("/dependency-test")
def dependency_test(message=Depends(say_hello)):
    return {
        "message": message
    }
def get_message(message=Depends(say_hello)):
    return message + " and I came through another dependency"
@router.get("/dependency-chain")
def dependency_chain(message=Depends(get_message)):
    return {
        "message": message
    }
@router.get("/current-user")
def current_user(user=Depends(get_current_user)):
    return{
        "user":user
    }
