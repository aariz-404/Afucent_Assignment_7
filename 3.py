try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    print("Result =", num1 / num2)

except ValueError:
    print("Invalid number entered.")

except ZeroDivisionError:
    print("Division by zero is not allowed.")