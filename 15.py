try:
    email = input("Enter Email: ")

    if "@" not in email:
        raise Exception("Email must contain @")

    if "." not in email:
        raise Exception("Email must contain .")

    if " " in email:
        raise Exception("Email cannot contain spaces.")

    print("Valid Email")

except Exception as e:
    print(e)