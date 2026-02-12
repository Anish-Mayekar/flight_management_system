from config import ADMIN_PASSWORD

def authenticate():
    password = input("Enter admin password: ")
    if password == ADMIN_PASSWORD:
        return True
    else:
        print("Invalid password!")
        return False
