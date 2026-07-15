balance = 0

while True:

    try:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = int(input("Enter Choice: "))

        if choice == 1:

            amount = float(input("Enter Amount: "))

            if amount <= 0:
                raise Exception("Invalid Amount.")

            balance += amount

            print("Deposit Successful")

        elif choice == 2:

            amount = float(input("Enter Amount: "))

            if amount <= 0:
                raise Exception("Invalid Amount.")

            if amount > balance:
                raise Exception("Insufficient Balance.")

            balance -= amount

            print("Withdrawal Successful")

        elif choice == 3:

            print("Balance =", balance)

        elif choice == 4:
            break

        else:
            raise Exception("Invalid Menu Choice.")

    except Exception as e:
        print(e)