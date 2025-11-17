print("===Simple calculator===")
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number:"))
operator = input("Enter operator (+, -, *, /):")

results = None

if operator == "+":
    result = number1 + number2
    print(f"The result of addition is: {result}")
elif operator == "-":
    result = number1 - number2
    print(f"The result of subtraction is: {result}")
elif operator == "*":
    result = number1 * number2
    print(f"The result of multiplication is: {result}")
elif operator == "/":
    if number2 != 0:
        result = number1 / number2
        print(f"The result of division is: {result}")
    else:
        print("Error:Cannot divide by zero!")
else:
    print("Invalid operator selected!")
