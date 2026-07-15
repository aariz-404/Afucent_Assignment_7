class InsufficientBalanceError(Exception):
    pass


balance = 5000

try:
    amount = float(input("Enter Withdrawal Amount: "))

    if amount > balance:
        raise InsufficientBalanceError("Insufficient Balance.")

    balance -= amount

    print("Remaining Balance =", balance)

except InsufficientBalanceError as e:
    print(e)