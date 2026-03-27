from cryptography.fernet import Fernet

key = b'9DBCAD66qC2hikfVunvbtZjwMqKlV9-GAoWjY09uV_I='

fernet = Fernet(key)

def encrypt(value):
    return fernet.encrypt(value.encode()).decode()

def decrypt(value):
    return fernet.decrypt(value.encode()).decode()