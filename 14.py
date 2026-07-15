try:
    password = input("Enter Password: ")

    if len(password) < 8:
        raise Exception("Password must contain at least 8 characters.")

    if not any(ch.isupper() for ch in password):
        raise Exception("Password must contain one uppercase letter.")

    if not any(ch.islower() for ch in password):
        raise Exception("Password must contain one lowercase letter.")

    if not any(ch.isdigit() for ch in password):
        raise Exception("Password must contain one digit.")

    print("Password Accepted")

except Exception as e:
    print(e)