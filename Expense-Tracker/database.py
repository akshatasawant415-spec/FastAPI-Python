from fastapi import FastAPI
import mysql.connector
connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="Password",
        database="Expense"
)
cursor=connection.cursor()
print("connection successful")