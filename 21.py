FILE = "students.txt"

def add_student():
    try:
        roll = input("Roll Number: ")

        try:
            file = open(FILE, "r")

            for line in file:
                if line.split(",")[0] == roll:
                    raise Exception("Roll Number Already Exists.")

            file.close()

        except FileNotFoundError:
            pass

        name = input("Name: ")
        age = input("Age: ")
        course = input("Course: ")
        marks = input("Marks: ")

        file = open(FILE, "a")
        file.write(f"{roll},{name},{age},{course},{marks}\n")
        file.close()

        print("Student Added Successfully.")

    except Exception as e:
        print(e)


def view_students():
    try:
        file = open(FILE, "r")

        for line in file:
            print(line.strip())

        file.close()

    except FileNotFoundError:
        print("No Records Found.")


def search_student():
    try:
        roll = input("Enter Roll Number: ")

        file = open(FILE, "r")

        found = False

        for line in file:
            data = line.strip().split(",")

            if data[0] == roll:
                print(line.strip())
                found = True
                break

        if not found:
            raise Exception("Student Not Found.")

        file.close()

    except Exception as e:
        print(e)


def update_student():
    try:
        roll = input("Enter Roll Number: ")

        file = open(FILE, "r")
        records = file.readlines()
        file.close()

        file = open(FILE, "w")

        found = False

        for line in records:
            data = line.strip().split(",")

            if data[0] == roll:
                data[1] = input("New Name: ")
                data[2] = input("New Age: ")
                data[3] = input("New Course: ")
                data[4] = input("New Marks: ")
                found = True

            file.write(",".join(data) + "\n")

        file.close()

        if not found:
            raise Exception("Student Not Found.")

    except Exception as e:
        print(e)


def delete_student():
    try:
        roll = input("Enter Roll Number: ")

        file = open(FILE, "r")
        records = file.readlines()
        file.close()

        file = open(FILE, "w")

        found = False

        for line in records:
            if line.split(",")[0] != roll:
                file.write(line)
            else:
                found = True

        file.close()

        if not found:
            raise Exception("Student Not Found.")

    except Exception as e:
        print(e)


while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        break

    else:
        print("Invalid Choice")