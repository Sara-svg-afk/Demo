# Update the login dictationary program using IF ELSE

data = {
    "sara":"sara123",
      "amos":"amos123",
      "aaroshi":"aaroshi123"
}

username = input("Enter username: ")
password = input("Enter password: ")

if username in data:
   
    if data[username] == password:
        print("Login successfull")
    else:
        print("Incorrect password!")
else:
    print("Username not found!")
