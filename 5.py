try:
    num = int(input("Enter a number: "))
    print("Number =", num)

except ValueError:
    print("Invalid Input.")

finally:
    print("Program Finished.")