from itertools import count
from multiprocessing import current_process
from multiprocessing.dummy import connection
from os import name

from persistence.db import get_connection
from security.cryto import encrypt, decrypt

class User:

    def __init__(self, id: int,name:str, curp:str, account:str, password:str):
        self.id = id
        self.name = name
        self.curp = curp
        self.account = account
        self.password = password
    
    
    def insert(name, curp, account, password):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT id FROM user WHERE account = %s", (account,))

        

    def insert_tarjeta(banco, tipotarjeta, numerotarjeta):
        connection = get_connection()
        cursor = connection.cursor()

        numerotarjeta_encrypt = encrypt(numerotarjeta)

        sql = "INSERT INTO tarjeta (banco, tipotarjeta, numerotarjeta) VALUES (%s, %s, %s)"
        cursor.execute(sql, (banco, tipotarjeta, numerotarjeta_encrypt))
        connection.commit()


        
        curp_encrypt = encrypt(current_process)
        password_encrypt = encrypt(password)


        sql = "INSERT INTO user (name, curp, account, password) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (name, curp_encrypt, count, password_encrypt))
        connection.commit()


        cursor.close()
        connection.close()
    
    def check_account_exists(account):
        connection = get_connection()
        cursor = connection.cursor()
        sql = "SELECT id FROM user WHERE account = %s"

        cursor.execute(sql, (account,))
        row = cursor.fetchone()
        #
        if row is not None:
            return True
        else:
            return False
        #
        #return row is not None

        #
        return cursor.fetchone() is not None

    def get_users():
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT id, name, curp, account, password FROM user"

        cursor.execute(sql)
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return [
        
            User(
                id = row["id"],
                name = row["name"],
                account = row["account"],
                curp = decrypt(row["curp"]),
                password = decrypt(row["password"])
                )
                for row in rows    
        ]

    def get_user_byaccount(account):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT id, name, curp, account, password FROM user WHERE account = %s"

        cursor.execute(sql, (account,))
        row = cursor.fetchone()

        if row is None:
            return None
        else:
            return User(
                id = row["id"],
                name = row["name"],
                account = row["account"],
                curp = decrypt(row["curp"]),
                password = decrypt(row["password"])
            )
