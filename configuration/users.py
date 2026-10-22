from routes import db_committer
from configuration.mariadb_conn import get_connection
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash



@db_committer
def add_user(name, email, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT Email FROM User WHERE Email = ?", (email,))
    execute = True
    for Email in cur:
        if Email == email:
            execute = False
    if execute:
        hashed_password = generate_password_hash(password)
        cur.execute(
            "INSERT INTO User (Name,Email,password) VALUES (?,?,?)",
            (name, email, hashed_password),
        )
        return {"success": True}
    return {"success": False}


# add_user("ak","ak@gmail.com","1234")


@db_committer
def authorize_user(email, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT User_id,Password FROM User WHERE Email = ?", (email,))
    for User_id, Password_hash in cur:
        if check_password_hash(Password_hash, password):
            return {"success": True, "user_id": User_id, "message": "Login Successful."}
        else:
            return {"success": False, "user_id": None, "message": "Login Failed."}


# authorize_user("ak@gmail.com","1234")
