try:
    filename = input("Enter file name: ")

    file = open(filename, "w")

    data = input("Enter data: ")

    file.write(data)

    file.close()

    print("Data Written Successfully.")

except PermissionError:
    print("Permission Denied.")

except Exception as e:
    print("Error:", e)