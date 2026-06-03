#Make a simple login system without registration using functions Function
 
def login(username, password):
    
    correct_user = "sara"
    correct_pass = "sara123"

    if username == correct_user and password == correct_pass:
        return True
    else:
        return False

# Main program
user = input("Enter username: ")
pw = input("Enter password: ")

if login(user, pw):
    print("Login Successful!")
else:
    print("Login Failed! Incorrect username or password.")
