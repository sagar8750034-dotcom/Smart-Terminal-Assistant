def calculate(num1, operation, num2):
    """Perform basic mathematical calculations. """

    if operation == "+":
        return num1 + num2

    elif operation == "-":
        return num1 - num2

    elif operation == "*":
        return num1 * num2

    elif operation == "/":
        if num2 == 0:
            raise ValueError("Cannot divide by zero. ")
        return num1 / num2

    else:
        raise ValueError("Invalid operation. Use one of the following: +, -, *, /.  ")