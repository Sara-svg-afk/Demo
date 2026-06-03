#Make a login system using registration Function to register 

def register():
    print(" Registration ")
    username = input("Create username: ")
    password = input("Create password: ")
    print("Registration successful!\n")
    return username, password


# Function to login
def login(ruser, rpass):
    print("Login")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == ruser and password == rpass:
        print("Login Successful!")
    else:
        print("Login Failed! Incorrect username or password.")


ruser, rpass = register()   
login(ruser, rpass)         
