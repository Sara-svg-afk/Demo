#Update the Calculator program using match

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Choose operation:")
print("1. Addition ")
print("2. Subtraction ")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice (1,2,3,4): ")

match choice:
    case "1":
        print("Result:", num1 + num2)
    case "2":
        print("Result:", num1 - num2)
    case "3":
        print("Result:", num1 * num2)
    case "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Cannot divide by zero!")
    case _:
        print("Invalid operation!")