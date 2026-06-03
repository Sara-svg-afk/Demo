a=input("Enter a number:")
inta=int(a)
b=input("Enter another number:")
intb=int(b)

addition=inta+intb
print(f"Addition:{addition}")
subtraction=inta-intb
print(f"Subtraction:{subtraction}")
multiply=inta*intb
print(f"Multiply:{multiply}")
if intb != 0:
    division = inta / intb
    print("Division:", division)
else:
    print("Error! Cannot be divided by 0")
