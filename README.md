# Banking Management System in Python

A CLI-based banking management system built with Python that encrypts sensitive account data using symmetric key encryption (`cryptography.fernet`). 

---

## Features

* **Account Management:** Create accounts with custom PINs, deposit initial funds, and auto-generate unique account numbers.
* **Authentication:** PIN-verified login system.
* **Core Banking Operations:**
  * Deposit funds
  * Withdraw funds (with balance validation)
  * Account-to-account money transfers
  * View current balance & account details
  * View transaction history and bank statements
* **Data Security & Encryption:**
  * Account PINs and transaction history are encrypted on-disk using Fernet symmetric encryption.
  * Local database stored in `db.json` with an auto-generated key stored in `secret.key`.

---

## Requirements

* Python 3.7+
* `cryptography` library

---

## Installation

1. **Clone or Download** the project files into a directory.
2. **Install dependencies:**
   ```bash
   pip install cryptography