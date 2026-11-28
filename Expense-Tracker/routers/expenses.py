from fastapi import APIRouter,HTTPException
router=APIRouter()
from repository import create_expenses,get_all_expenses,get_expense_by_id,update_expenses,delete_expenses
from user_repository import create_user
from auth import hash_password
from schemas import ExpenseCreate,UserCreate
@router.get("/")
def main_page():
    return{
        "message":"This is homepage"
    }
@router.post("/expense")
def post_expense(expense:ExpenseCreate):
    expense_id=create_expenses(
        expense.title,
        expense.amount,
        expense.category
    )
    return{
        "Message":"Expense added",
        "expense_id":expense_id
    }
@router.get("/allexpenses")
def get_all_expense():
    expenses=get_all_expenses()
    return{
        "Message":"All expenses",
        "Expenses":expenses
    }
@router.get("/expense/{id}")
def get_expenses_by_id(id):
    expense=get_expense_by_id(id)
    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )
    return{
        "Message":"Expense",
        "Expense":expense
    }
@router.put("/update/{id}")
def update_expense(id,expense:ExpenseCreate):
    expense=update_expenses(
        expense.title,
        expense.amount,
        expense.category,
        id
    )
    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )
    return{
        "Message":"Expense updated",
        "Updated expense":expense
    }
@router.delete("/delete/{id}")
def delete_expense(id):
    expense=delete_expenses(id)
    return{
        "Message":"Expense deleted",
        "id":id
    }

