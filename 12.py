try:
    marks = float(input("Enter Marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks should be between 0 and 100.")

    print("Valid Marks")

except ValueError as e:
    print(e)