# Make a login system using registration using function

usernames = []
def register():
    username = input("Enter your username: ")
    for i in usernames:
         if username in i:
            print("This username is already used....Try with other user name")
            return

    password = input("Enter your password: ")
    dict_credentials = {username:password}
    usernames.append(dict_credentials)
    print(usernames)

def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    for i in usernames:
        if username in i and i[username] == password:
            print("login Successfull.")
            break
    else:
        print("Login Failed")
        

while True:
    choice = int(input("Enter 1 for register, 2 for login and 3 for exit: "))
    match choice:
        case 1:
            register()
        case 2:
            login()
        case 3:
            break
        case _:
            print("Invalid Input. Please try again...")