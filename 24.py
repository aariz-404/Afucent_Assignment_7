import os

while True:

    print("\n1. Create File")
    print("2. Read File")
    print("3. Write File")
    print("4. Delete File")
    print("5. Exit")

    choice = input("Enter Choice: ")

    try:

        if choice == "1":

            name = input("Enter File Name: ")

            open(name, "w").close()

            print("File Created.")

        elif choice == "2":

            name = input("Enter File Name: ")

            file = open(name, "r")

            print(file.read())

            file.close()

        elif choice == "3":

            name = input("Enter File Name: ")

            data = input("Enter Data: ")

            file = open(name, "a")

            file.write(data + "\n")

            file.close()

            print("Data Written.")

        elif choice == "4":

            name = input("Enter File Name: ")

            os.remove(name)

            print("File Deleted.")

        elif choice == "5":
            break

        else:
            raise Exception("Invalid Menu Choice.")

    except FileNotFoundError:
        print("File Not Found.")

    except PermissionError:
        print("Permission Denied.")

    except OSError:
        print("Invalid File Name.")

    except Exception as e:
        print(e)