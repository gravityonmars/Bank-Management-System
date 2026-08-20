import random
import json
import os

DB_FILE = "db.json"
class Bank():
    def __init__(self):
        self.accounts = self.load_data()

    def load_data(self):
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r") as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return {}
        return {}

    def save_data(self):
        with open("db.json","w") as file:
            json.dump(self.accounts, file, indent=4)
            

    def create_account(self, account_holder_name, balance, number, pin):
        print("--------------------------------------------------------------------------------------------")
        print("Account Successfuly Created!")
        account_number = account_holder_name[0:2].upper() + "".join(str(random.randint(0, 9)) for _ in range(10))        
        print(f'Account Number: {account_number}')
        print(f'Account Holder Name: {account_holder_name}')
        print(f'Balance: {balance}')
        print(f'Number: {number}')
        print(f'Pin: ****')
        self.accounts[account_number] = {
            "name": account_holder_name,
            "number": number,
            "balance": balance,
            "pin": pin
        }
        self.save_data()
        print("--------------------------------------------------------------------------------------------")

    def view_details(self, account_number):
            account = self.accounts[account_number]
            print(f"Account Number: {account_number}")
            print(f"Account Holder Name: {account['name']}")
            print(f"Balance: {account['balance']}")
            print(f"Number: {account['number']}")
    
    def deposit(self, account_number):
        amount = int(input("How much do you want to deposit? "))
    
        if amount > 0:
            print(f"Succesfully Deposited {amount} to {account_number}")
            self.accounts[account_number]["balance"] += amount
            self.save_data()
            print(f"New Balance = {self.accounts[account_number]['balance']}")
        else:
            print("Amount must be greater than 0")
    def withdraw(self, account_number):
        amount = int(input("How much do you want to withdraw? "))
    
        if amount <= self.accounts[account_number]['balance']:
            print(f"Succesfully withdrawn {amount} from {account_number}")
            self.accounts[account_number]["balance"] -= amount
            self.save_data()
            print(f"New Balance = {self.accounts[account_number]['balance']}")
        else:
            print("Amount must be less than balance")

my_bank = Bank()

    

print("Welcome to the bank!!!")


while True:
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")


    choice = input("What service you want today (1-3)? ")

    if choice == "1":
        print("Create Account")
        account_holder_name = input("Enter account holders name: ")
        number = input("Enter number: ")
        pin = input("Enter your 4 digit pin: ")
        confirm_pin = input("Confrim your 4 digit pin: ")
        if len(pin) == 4:
            if pin == confirm_pin:
                if len(number) == 10:
                    try:
                        balance = int(input("Enter initial balance: "))
                        if balance > 1000:
                            my_bank.create_account(account_holder_name, balance, number, pin)
                        else:
                            print("Balance must be greater than 1000")
                    except ValueError:
                        print("Balance must be a digit.")
                else:
                    print("Number must be 10 digits")
            else:
                print("Pin and Confirm pin not same")
        else:
            print("Pin must be 4 digit.")
    elif choice == "2":
        account_number = input("Enter account number: ")
        pin = input("Enter pin: ")
        db = my_bank.load_data()
        if account_number in db:
            if db[account_number]["pin"] == pin:
                print("Login Successful!!")
                while True:
                    print("1. View Account Details")
                    print("2. Deposit")
                    print("3. Withdraw")
                    print("4. Logout")
                    
                    choice = input("What you want to do today (1-4)?")
                    if choice == "1":
                        print("View Account Details")
                        my_bank.view_details(account_number)
                    elif choice == "2":
                        print("Deposit")
                        my_bank.deposit(account_number)
                    elif choice == "3":
                        print("Withdraw")
                        my_bank.withdraw(account_number)
                    elif choice == "4":
                        print("Logout")
                        break
                    else:
                        print("Invalid Input. Choice should be between 1-4.")
            else:
                print("Pin wrong")
        else:
            print("Account number wrong")
    elif choice == "3":
        print("Exit")
        break
    else:
        print("Invalid Input. Enter choice 1, 2 or 3!")
