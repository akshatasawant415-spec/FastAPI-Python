from database import cursor,connection
import mysql.connector
import logging
logger=logging.getLogger(__name__)
def get_all_students():
    cursor.execute("SELECT * FROM students")
    rows=cursor.fetchall()
    return rows
def create_student(student):
    sql="""INSERT INTO students(name,age,course)
       VALUES(%s,%s,%s)"""
    values=(student.name,student.age,student.course)
    try:
        cursor.execute(sql,values)
        connection.commit()
        return True
    except mysql.connector.Error as e:
        logger.error("Database error occured",exc_info=True)
        connection.rollback()
        return False
def update_student_db(id,student):
    sql="""UPDATE students SET name=%s,course=%s,age=%s
       WHERE id=%s"""
    values=(student.name,student.course,student.age,id)
    cursor.execute(sql,values)
    connection.commit()
    return cursor.rowcount
def delete_student_db(id):
    sql="""DELETE FROM students WHERE id=%s"""
    values=(id,)
    cursor.execute(sql,values)
    connection.commit()
    return cursor.rowcount
def get_user_by_username(username):
    sql="""SELECT * FROM user WHERE username=%s
    """
    cursor.execute(sql,(username,))
    return cursor.fetchone()
def create_user(username,hashed_password):
    sql="""INSERT INTO user (username,paassword_hash) VALUES(%s,%s)"""
    values=(username,hashed_password)
    try:
        cursor.execute(sql,values)
        connection.commit()
        return "Success"
    except mysql.connector.Error as e:
        connection.rollback()
        if e.errno==1062:
            return "Duplicate"
        print("Database Error :",e)
        return "Error"
    