from database import connection,cursor
from fastapi import HTTPException
def create_expenses(title,amount,category):
    sql="""INSERT INTO Expenses(title,amount,category)
    VALUES(%s,%s,%s)"""
    cursor.execute(sql,(title,amount,category))
    connection.commit()
    return cursor.lastrowid
def get_all_expenses():
    sql="""SELECT * FROM Expenses"""
    cursor.execute(sql)
    rows=cursor.fetchall()
    return rows
def get_expense_by_id(id):
    sql="""SELECT * FROM Expenses WHERE id=%s"""
    cursor.execute(sql,(id,))
    rows=cursor.fetchone()
    return rows
def update_expenses(title,amount,category,id):
    sql="""UPDATE Expenses SET title=%s,amount=%s,category=%s WHERE id=%s """
    cursor.execute(sql,(title,amount,category,id))
    connection.commit()
    if cursor.rowcount==0:
         raise HTTPException(
              status_code=404,
              detail="Expense not found"
         )
    return {
        "Updated expense":title,
        "amount":amount,
        "category":category
    }
def delete_expenses(id):
    sql="""DELETE FROM Expenses WHERE id=%s"""
    cursor.execute(sql,(id,))
    connection.commit()
    if cursor.rowcount==0:
            raise HTTPException(
                status_code=404,
                detail="Expense not found"
            )
    return{
        "message":"Expense deleted successfully"
    }
