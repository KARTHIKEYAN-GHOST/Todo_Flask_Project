from routes import db_committer
from configuration.mariadb_conn import get_or_create_connection
from datetime import datetime


@db_committer
def add_todo(user_id, title, description):
    conn = get_or_create_connection()
    cur = conn.cursor()
    cur.execute("SELECT Title,Completed from Todo WHERE User_id = ?", (user_id,))
    execute = True
    for Title, Completed in cur:
        if Title == title and Completed == 0:
            execute = False
    if execute:
        cur.execute("INSERT INTO Todo (User_id,Title,Description,Completed) VALUES (?,?,?,?)",(user_id, title, description, 0),)
        return True
    return False


# add_todo(1,"lsknv","aslfnad",0)


@db_committer
def get_todo(user_id):
    conn = get_or_create_connection()
    cur = conn.cursor()
    cur.execute("SELECT Unique_id, Title,Description,Completed from Todo WHERE User_id = ?", (user_id,))
    todo_list = []
    for Unique_id, Title, Description, Completed in cur:
        todo_dict = {}
        todo_dict["Unique_id"] = Unique_id
        todo_dict["Title"] = Title
        todo_dict["Description"] = Description
        todo_dict["Completed"] = Completed
        todo_list.append(todo_dict)
    return todo_list


# get_todo(1)


@db_committer
def update_todo(user_id, unique_id):
    conn = get_or_create_connection()
    cur = conn.cursor()
    cur.execute("SELECT Completed FROM Todo WHERE User_id = ? AND Unique_id = ?",(user_id, unique_id),)
    execute = True
    for Completed in cur:
        if Completed[0] == 1:
            execute = False
    if execute:
        cur.execute("UPDATE Todo SET Updated_on = ?, Completed = 1 WHERE User_id = ? AND Unique_id = ?",(datetime.now() ,user_id, unique_id),)
        return True
    return False


# update_todo(1,1)

@db_committer
def edit_todo(user_id, unique_id, title, description):
    conn = get_or_create_connection()
    cur = conn.cursor()
    cur.execute("UPDATE Todo SET Title = ?, Description = ? WHERE User_id = ? AND Unique_id = ?",(title, description, user_id, unique_id) )
    return cur.rowcount == 1


@db_committer
def delete_todo(user_id, unique_id):
    conn = get_or_create_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Todo WHERE User_id = ? AND Unique_id = ?", (user_id, unique_id))
    return cur.rowcount == 1


# delete_todo(1)
