def check_number(num):

    if num < 0:
        raise Exception("Negative Number Not Allowed.")

    print("Valid Number")


try:
    number = int(input("Enter Number: "))
    check_number(number)

except Exception as e:
    print(e)