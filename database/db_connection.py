import pymysql

def connect_db():
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="phonepe_db"
    )
    return conn