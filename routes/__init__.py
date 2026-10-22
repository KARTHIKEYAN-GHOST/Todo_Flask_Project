
from flask import request
from configuration.mariadb_conn import get_or_create_connection
from functools import wraps


def db_committer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            conn = get_or_create_connection()
        except Exception as e:
            print(e)
            return {
                "error" : "DB Connection Issue"
            }
        resp = func(*args, **kwargs)
        if request.method in ['POST', 'PUT', 'DELETE']:
            conn.commit()
        else:
            conn.rollback()
        return resp
    return wrapper
