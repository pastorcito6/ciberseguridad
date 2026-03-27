#pymysql
import pymysql

def get_db_connection():
    return pymysql.Connect(
        host='localhost',
        user='root',
        password='admin',
        database='dogodb',
    )