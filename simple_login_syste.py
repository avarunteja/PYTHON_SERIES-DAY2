username = "admin"
password = "123456"

def login(user, pwd):
    if user == username and pwd == password:
        print("Login successful!")
    else:
        print("Invalid username or password.")

u = input("Enter username: ")
p = input("Enter password: ")

login(u, p)