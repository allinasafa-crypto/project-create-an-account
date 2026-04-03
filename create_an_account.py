import os

print("Welcome to Bank Management System")

username = input("Enter your username: ")
filename = username + ".txt"

try:
    if os.path.exists(filename):

        print("Account found!")

        with open(filename, "r") as f:
            balance = float(f.read())

        print("1. Deposit")
        print("2. Withdraw")

        choice = input("Enter your choice: ")

        amount = float(input("Enter amount: "))

        if choice == "1":
            balance = balance + amount
            print("Money deposited!")

        elif choice == "2":
            if amount > balance:
                print("Insufficient balance!")
            else:
                balance = balance - amount
                print("Money withdrawn!")

        else:
            print("Invalid option!")

        with open(filename, "w") as f:
            f.write(str(balance))

        print("Your new balance is:", balance)

    else:

        print("Account does not exist")
        create = input("Do you want to create account? (yes/no): ")

        if create.lower() == "yes":

            balance = float(input("Enter initial balance: "))

            with open(filename, "w") as f:
                f.write(str(balance))

            print("Account created successfully!")

        else:
            print("Program ended")

except ValueError:
    print("Invalid input! Please enter numbers only.")