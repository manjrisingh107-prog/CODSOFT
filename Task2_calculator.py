start = input("Enter YES to start the calculator: ").upper()

while start == 'YES':
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("\nChoose an operation:")
    print("+ for Addition")
    print("- for Subtraction")
    print("* for Multiplication")
    print("/ for Division")

    operation = input("Enter operation: ")

    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error! Division by zero is not allowed."
    else:
        result = "Invalid operation!"

    print("Result:", result)

    start = input("Enter YES to proceed and NO to leave: ").upper()

print("Calculator Closed.")


