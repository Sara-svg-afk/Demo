# Create a list of usernames
# Input a username from the user
# Check if the username is present in the list or not

list=[1,2,3,4,5,6]
a=int(input("Enter a number"))
print(a in list)

# 2. Create a dictionary of usernames and passwords, 
# 	extract all the usernames from the dictionary and 	input username from the user and check if the 	username is present in the extracted list of 	usernames

dict={"sara":"sara123",
      "amos":"amos123",
      "aaroshi":"aaroshi123"}

name=dict.keys()
print(name)

names=input("Enter username:")
print(names in name)