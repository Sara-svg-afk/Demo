num = int(input("Enter a number: "))

for i in range(1, 11):
    print( num * i)




    #Check if a given number is palindrome or not

num = input("Enter a number: ")

rev = num[::-1]

if num == rev:
    print(num, "is a Palindrome")
else:
    print(num, "is Not a Palindrome")
