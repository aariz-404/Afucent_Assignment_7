try:
    num = int(input("Enter an integer: "))
    print("You entered:", num)

except ValueError:
    print("Invalid Input! Please enter an integer.")