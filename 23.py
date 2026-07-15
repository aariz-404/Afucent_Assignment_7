FILE = "users.txt"

while True:

    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        try:
            username = input("Username: ")
            password = input("Password: ")
            email = input("Email: ")

            if len(password) < 8:
                raise Exception("Password too short.")

            if "@" not in email or "." not in email:
                raise Exception("Invalid Email.")

            file = open(FILE, "a")

            file.write(f"{username},{password},{email}\n")

            file.close()

            print("Registration Successful")

        except Exception as e:
            print(e)

    elif choice == "2":

        try:
            username = input("Username: ")
            password = input("Password: ")

            file = open(FILE, "r")

            found = False

            for line in file:
                data = line.strip().split(",")

                if data[0] == username and data[1] == password:
                    found = True
                    break

            file.close()

            if found:
                print("Login Successful")
            else:
                raise Exception("Invalid Username or Password.")

        except FileNotFoundError:
            print("No Users Registered.")

        except Exception as e:
            print(e)

    elif choice == "3":
        break

    else:
        print("Invalid Choice")