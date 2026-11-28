from fastapi import HTTPException
from database import connection,cursor
def create_user(username,password_hash):
    sql="""INSERT INTO Users (username,password_hash)
    VALUES (%s,%s)"""
    cursor.execute(sql,(username,password_hash))
    connection.commit()
    return cursor.lastrowid
def get_user_by_username(username):
    sql="""SELECT * FROM Users WHERE username=%s"""
    cursor.execute(sql,(username,))
    user=cursor.fetchone()
    return user
