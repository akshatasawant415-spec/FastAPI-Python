from fastapi import FastAPI
from auth import router as auth_router
app=FastAPI()
app.include_router(auth_router)
from routers.tasks import router as task_router
app.include_router(task_router)