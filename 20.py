while True:

    try:
        number = int(input("Enter an Integer: "))
        print("You Entered:", number)
        break

    except ValueError:
        print("Invalid Integer. Try Again.")