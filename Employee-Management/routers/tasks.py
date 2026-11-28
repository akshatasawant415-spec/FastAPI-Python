from fastapi import APIRouter,Depends,HTTPException
from schemas import TaskCreate,TaskUpdate
from auth import get_current_user
from repository import create_task,get_tasks_by_user,get_tasks_by_id,get_user_by_username,update_task,delete_task
router=APIRouter()
@router.post("/tasks")
def create_new_task(
    task:TaskCreate,
    current_user=Depends(get_current_user)
):
    user_id=current_user["user_id"]
    task_id=create_task(
        task.title,
        task.description,
        user_id
    )
    return{
        "message":"Task created successfully",
        "task_id":task_id
    }
@router.get("/tasks")
def get_tasks(
    current_user=Depends(get_current_user)
):
    user_id=current_user["user_id"]
    tasks=get_tasks_by_user(user_id)
    return tasks
@router.get("/tasks/{task_id}")
def get_tasks(
    task_id:int,
    current_user=Depends(get_current_user)
    
):
    user_id=current_user["user_id"]
    task=get_tasks_by_id(task_id,user_id)
    if task is None:  
     raise HTTPException(
        status_code=404,
        detail="Task not found"
     )
    return task
@router.put("/tasks/{task_id}")
def update_tasks(
    task_id:int,
    task:TaskUpdate,
    current_user=Depends(get_current_user)
):
   user_id=current_user["user_id"]
   result=update_task(
      task.title,
      task.description,
      task.completed,
      task_id,
      user_id
   )
   return result
@router.delete("/tasks/{task_id}")
def delete_tasks(
   task_id:int,
   current_user=Depends(get_current_user)
):
   user_id=current_user["user_id"]
   task=delete_task(task_id,user_id)
   if task==0:
      raise HTTPException(
         status_code=404,
         detail="Task not found"
      )
   return{
      "message":"Task deleted"      
    }

   