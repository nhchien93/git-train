import os

def login():
    if os.getenv("USERNAME") is not None:
        print("Login successful!")
        return True
    else:
        print("Login failed!")
        return False
