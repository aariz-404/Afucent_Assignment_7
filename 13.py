try:
    age = int(input("Enter Age: "))

    if age < 0:
        raise ValueError("Age cannot be negative.")

    if age > 120:
        raise ValueError("Age cannot be greater than 120.")

    print("Valid Age")

except ValueError as e:
    print(e)