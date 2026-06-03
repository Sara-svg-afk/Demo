# Update the calculator program using IF…ELSE

a=input("Enter a number:")
inta=int(a)
b=input("Enter another number:")
intb=int(b)

print("Select operation")
print("1.Addition")
print("2.Subtraction")
print("3.Multiply")
print("4.Division")

choice=input("Enter your choice:")

if choice=='1':
    c=inta+intb
    print(c)

elif choice=='2':
    d=inta-intb
    print(d)  

elif choice=='3':
    e=inta*intb
    print(e)

elif choice=='4':
    if intb != 0:
      f = inta / intb
      print(f) 
    else:
      print("Error! Cannot be divided by 0")
