from fastapi import FastAPI
app=FastAPI()
from routers.expenses import router as routers_expense
app.include_router(routers_expense)
from routers.users import router as routers_users
app.include_router(routers_users)