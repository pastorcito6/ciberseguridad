from asyncio import log
from itertools import count
from multiprocessing import current_process
from unicodedata import name

from entities.User import User
from getpass import getpass

def register_user():
    name = input("Nombre: ")
    account = input("Cuenta: ").strip()
    curp = input("CURP: ")
    password = getpass("contraseña: ")

def register_terjeta():
    idtarjeta = input("ID tarjeta: ")
    banco = input("Banco: ")
    tipotarjeta = input("Tipo de tarjeta: ")
    numerotarjeta = input("Numero de tarjeta: ")

    
    if User.check_account_exists(count):
        print(" No se puede registrar. Esa cuenta ya existe.")
    else:
        User.insert(name, current_process, count, password)
        User.insert_tarjeta(banco, tipotarjeta, numerotarjeta)  
    return

        

    User.insert(name, curp, account, password)

    print(" Usuario registrado correctamente.")
def views_users():
    users = User.get_users()
    for user in users:
        print(f"ID: {user.id}, Nombre: {user.name}, Cuenta: {user.account}, Curp: {user.curp}, Contraseña: {user.password}")
def login():
    account = input("Cuenta: ")
    password = getpass("Contraseña: ")

    user = User.get_user_byaccount(account)
    if user and user.password == password:
        return True
    else:
        return False

if __name__ == "__main__":
    print("Inicio de sesion ")
    if login():
        print("seleccione una opcion del menu")
        print("1.- Registrar usuario")
        print("2.- consultar usuarios")
        print("3.- Registrar tarjeta")

        opcion = int(input())
    if opcion == 1:
            register_user()
    elif opcion == 2:
            views_users()
    elif opcion == 3:
            register_terjeta()
    else:
        print("Credenciales incorrectas")