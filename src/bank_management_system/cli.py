"""Interactive command-line interface."""

from .bank import Bank


def main() -> None:
    """Run the interactive banking application."""
    my_bank = Bank()

    print("Welcome to the bank!!!")

    while True:
        print("\n1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("What service do you want today (1-3)? ")

        if choice == "1":
            print("\n--- Create Account ---")
            account_holder_name = input("Enter account holder's name: ")
            number = input("Enter number: ")
            pin = input("Enter your 4 digit pin: ")
            confirm_pin = input("Confirm your 4 digit pin: ")

            if len(pin) == 4 and pin.isdigit():
                if pin == confirm_pin:
                    if len(number) == 10 and number.isdigit():
                        try:
                            balance = int(input("Enter initial balance: "))
                            if balance > 1000:
                                my_bank.create_account(
                                    account_holder_name, balance, number, pin
                                )
                            else:
                                print("Initial balance must be greater than 1000")
                        except ValueError:
                            print("Balance must be a digit.")
                    else:
                        print("Number must be a 10-digit numeric value.")
                else:
                    print("Pin and Confirm pin do not match.")
            else:
                print("Pin must be a 4-digit number.")

        elif choice == "2":
            print("\n--- Login ---")
            account_number = input("Enter account number: ")
            pin = input("Enter pin: ")

            if account_number in my_bank.accounts:
                if my_bank.accounts[account_number]["pin"] == pin:
                    print("\nLogin Successful!!")
                    while True:
                        print("\n1. View Account Details")
                        print("2. Deposit")
                        print("3. Withdraw")
                        print("4. Transfer")
                        print("5. Transaction History")
                        print("6. Logout")

                        choice = input("What do you want to do today (1-6)? ")
                        if choice == "1":
                            my_bank.view_details(account_number)
                        elif choice == "2":
                            my_bank.deposit(account_number)
                        elif choice == "3":
                            my_bank.withdraw(account_number)
                        elif choice == "4":
                            my_bank.amount_transfer(account_number)
                        elif choice == "5":
                            my_bank.view_statement(account_number)
                        elif choice == "6":
                            print("Logging out...")
                            break
                        else:
                            print("Invalid Input. Choice should be between 1-6.")
                else:
                    print("Incorrect PIN.")
            else:
                print("Account number not found.")

        elif choice == "3":
            print("Thank you for using the bank!")
            break
        else:
            print("Invalid Input. Enter choice 1, 2 or 3!")


if __name__ == "__main__":
    main()
