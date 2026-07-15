student = {
    "Name": "Aariz",
    "Age": 20,
    "Course": "B.Tech"
}

try:
    key = input("Enter key: ")

    print(student[key])

except KeyError:
    print("Key Not Found.")