"""Bank account storage and operations."""

import json
import os
import random

from cryptography.fernet import Fernet


DB_FILE = "db.json"
KEY_FILE = "secret.key"


class Bank:
    def __init__(self):
        self.key = self.generate_key()
        self.fernet = Fernet(self.key)
        self.accounts = self.load_data()

    def generate_key(self):
        if os.path.exists(KEY_FILE):
            with open(KEY_FILE, "rb") as key_file:
                return key_file.read()

        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
        return key

    def encrypt_data(self, data: str) -> str:
        return self.fernet.encrypt(data.encode()).decode()

    def decrypt_data(self, token: str) -> str:
        return self.fernet.decrypt(token.encode()).decode()

    def load_data(self):
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r") as file:
                try:
                    raw_data = json.load(file)
                    decrypted_accounts = {}

                    for acc_num, details in raw_data.items():
                        raw_txns = self.decrypt_data(details.get("transactions", ""))
                        transactions = json.loads(raw_txns) if raw_txns else []

                        decrypted_accounts[acc_num] = {
                            "name": details["name"],
                            "number": details["number"],
                            "balance": details["balance"],
                            "pin": self.decrypt_data(details["pin"]),
                            "transactions": transactions,
                        }
                    return decrypted_accounts
                except (json.JSONDecodeError, Exception):
                    return {}
        return {}

    def save_data(self):
        encrypted_accounts = {}
        for acc_num, details in self.accounts.items():
            str_transaction = json.dumps(details["transactions"])
            encrypted_accounts[acc_num] = {
                "name": details["name"],
                "number": details["number"],
                "balance": details["balance"],
                "pin": self.encrypt_data(details["pin"]),
                "transactions": self.encrypt_data(str_transaction),
            }

        with open(DB_FILE, "w") as file:
            json.dump(encrypted_accounts, file, indent=4)

    def amount_transfer(self, account_number):
        receiver_account_number = input("Enter receiver account number: ")
        if receiver_account_number not in self.accounts:
            print("Receiver account number not found.")
            return

        if receiver_account_number == account_number:
            print("Cannot transfer money to yourself.")
            return

        try:
            amount = int(input("Enter amount to transfer: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                return

            if self.accounts[account_number]["balance"] >= amount:
                choice = input(
                    f"{amount} to transfer to {receiver_account_number} (Y/N): "
                ).upper()
                if choice == "Y":
                    self.accounts[account_number]["balance"] -= amount
                    self.accounts[receiver_account_number]["balance"] += amount

                    self._transaction_history(
                        account_number,
                        "TRANSFER_OUT",
                        amount,
                        f"To {receiver_account_number}",
                    )
                    self._transaction_history(
                        receiver_account_number,
                        "TRANSFER_IN",
                        amount,
                        f"From {account_number}",
                    )

                    self.save_data()
                    print(
                        f"{amount} transferred from {account_number} "
                        f"to {receiver_account_number}"
                    )
            else:
                print("Insufficient Balance.")
        except ValueError:
            print("Enter a valid number.")

    def create_account(self, account_holder_name, balance, number, pin):
        print("-" * 109)
        print("Account Successfully Created!")
        prefix = (
            account_holder_name[0:2].upper()
            if len(account_holder_name) >= 2
            else "XX"
        )
        account_number = prefix + "".join(
            str(random.randint(0, 9)) for _ in range(10)
        )

        print(f"Account Number: {account_number}")
        print(f"Account Holder Name: {account_holder_name}")
        print(f"Balance: {balance}")
        print(f"Number: {number}")
        print("Pin: ****")

        self.accounts[account_number] = {
            "name": account_holder_name,
            "number": number,
            "balance": balance,
            "pin": pin,
            "transactions": [],
        }
        self._transaction_history(
            account_number, "Initial Deposit", balance, "Account Generation"
        )
        self.save_data()
        print("-" * 109)

    def view_details(self, account_number):
        account = self.accounts[account_number]
        print(f"Account Number: {account_number}")
        print(f"Account Holder Name: {account['name']}")
        print(f"Balance: {account['balance']}")
        print(f"Number: {account['number']}")

    def deposit(self, account_number):
        try:
            amount = int(input("How much do you want to deposit? "))
            if amount > 0:
                self.accounts[account_number]["balance"] += amount
                self._transaction_history(
                    account_number, "DEPOSIT", amount, "Cash Deposit"
                )
                self.save_data()
                print(f"Successfully Deposited {amount} to {account_number}")
                print(f"New Balance = {self.accounts[account_number]['balance']}")
            else:
                print("Amount must be greater than 0")
        except ValueError:
            print("Invalid input. Amount must be a number.")

    def withdraw(self, account_number):
        try:
            amount = int(input("How much do you want to withdraw? "))
            if amount <= 0:
                print("Amount must be greater than 0")
            elif amount <= self.accounts[account_number]["balance"]:
                self.accounts[account_number]["balance"] -= amount
                self._transaction_history(
                    account_number, "WITHDRAW", amount, "Cash Withdrawn"
                )
                self.save_data()
                print(f"Successfully withdrawn {amount} from {account_number}")
                print(f"New Balance = {self.accounts[account_number]['balance']}")
            else:
                print("Insufficient balance!")
        except ValueError:
            print("Invalid input. Amount must be a number.")

    def _transaction_history(
        self, account_number: str, transaction_type: str, amount: int, details: str = ""
    ):
        record = {
            "type": transaction_type,
            "amount": amount,
            "balance_after": self.accounts[account_number]["balance"],
            "details": details,
        }
        self.accounts[account_number]["transactions"].append(record)

    def view_statement(self, account_number):
        transactions = self.accounts[account_number]["transactions"]

        if not transactions:
            print("No Transaction Found")
            return

        print(
            f"{'Type':<16} | {'Amount':<10} | "
            f"{'Balance After':<15} | {'Details':<20}"
        )
        print("-" * 68)
        for txn in transactions:
            print(
                f"{txn['type']:<16} | {txn['amount']:<10} | "
                f"{txn['balance_after']:<15} | {txn.get('details', ''):<20}"
            )
