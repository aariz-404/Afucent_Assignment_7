username = "admin"
password = "python123"

attempt = 0

while attempt < 3:

    try:
        user = input("Username: ")
        pwd = input("Password: ")

        if user == username and pwd == password:
            print("Login Successful")
            break

        else:
            attempt += 1
            print("Invalid Credentials")

            if attempt == 3:
                raise Exception("Maximum Login Attempts Reached.")

    except Exception as e:
        print(e)
        break