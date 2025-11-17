# Decision making

number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number:"))
operator = input("Enter operator (+, -, *, /):")

results = None

if operator == "+":
    result = number1 + number2
elif operator == "-":
    result = number1 - number2
elif operator == "*":
    result = number1 * number2
elif operator == "/":
    if number2 == 0:
        result = "error: devision by zero is not allowed"
    else:
        result = number1 / number2
else:
    result = "Error:Invalid operator."

print("Results:", result)
