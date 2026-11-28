from database import connection,cursor
def create_user(username,password_hash):
    sql="""INSERT INTO users (username,password_hash)
    VALUES(%s,%s)"""
    cursor.execute(sql,(username,password_hash,))
    connection.commit()
    return cursor.lastrowid
def get_user_by_username(username):
    sql="""SELECT id, username,password_hash,role FROM users WHERE username=%s"""
    cursor.execute(sql,(username,))
    return cursor.fetchone()
def create_task(title,description,user_id):
    sql="""INSERT INTO tasks (title,description,user_id)
    VALUES(%s,%s,%s)"""
    cursor.execute(sql,(title,description,user_id,))
    connection.commit()
    return cursor.lastrowid
def get_tasks_by_user(user_id):
    sql="""SELECT id,title,description,completed,user_id FROM tasks WHERE user_id=%s"""
    cursor.execute(sql,(user_id,))
    return cursor.fetchall()
def get_tasks_by_id(task_id,user_id):
    sql="""SELECT id,title,description,completed,user_id FROM tasks Where id=%s AND user_id =%s"""
    cursor.execute(sql,(task_id,user_id,))
    return cursor.fetchone()
def update_task(title,description,completed,task_id,user_id):
    sql="""UPDATE tasks SET title=%s,description=%s,completed=%s WHERE id=%s AND user_id=%s"""
    cursor.execute(sql,(title,description,completed,task_id,user_id))
    connection.commit()
def delete_task(task_id,user_id):
    sql="""DELETE FROM tasks WHERE id=%s AND user_id=%s"""
    cursor.execute(sql,(task_id,user_id,))
    connection.commit()
    return cursor.rowcount
