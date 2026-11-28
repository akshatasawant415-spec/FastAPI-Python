from fastapi import FastAPI,Request
import time
import logging
logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)
logger.info("FastAPI application started")
from routers import students,user
from exceptions import StudentNotFoundError
from fastapi.responses import JSONResponse
app=FastAPI()
app.include_router(students.router)
app.include_router(user.router)
@app.exception_handler(StudentNotFoundError)
def student_not_found_handler(
    request:Request,
    exc:StudentNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={
            "message":"Student not found"
        }
    )
@app.exception_handler(Exception)
def general_exception_handler(request:Request,exc:Exception):
    return JSONResponse(
        status_code=500,
        content={
            "message":"Internal server error"
        }
    )
@app.middleware("http")
async def log_requests(request:Request,call_next):
    start_time=time.time()
    response=await call_next(request)
    process_time=time.time()-start_time
    print(request.method,request.url.path,response.status_code,process_time)
    logger.info(f"{request.method}{request.url.path}-{response.status_code}")
    return response
