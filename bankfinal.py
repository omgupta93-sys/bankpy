
# ==========================================
#          BANK MANAGEMENT SYSTEM
# ==========================================


# 1. BANK ACCOUNT CLASS


class BankAccount:

    def __init__(self, name, acc_no, balance=0):
        # Private attribute to protect the account balance
        self.__balance = balance

        # Public attributes
        self.name = name
        self.acc_no = acc_no

    # Display account information
    def show_details(self):
        print("\n----- Account Details -----")
        print(f"Name: {self.name}")
        print(f"Account Number: {self.acc_no}")
        print(f"Balance: ₹{self.__balance:.2f}")

    # Return the current balance
    def get_balance(self):
        return self.__balance

    # Display current balance
    def check_balance(self):
        print(f"Current Balance: ₹{self.get_balance():.2f}")

    # Deposit money
    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount!")
            return False

        else:
            self.__balance += amount
            print("Deposit successful!")
            self.record_transaction("Deposit", amount)
            self.check_balance()
            return True
            

    # Withdraw money
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount!")
            return False

        elif amount > self.__balance:
            print("Insufficient balance!")
            return False

        else:
            self.__balance -= amount
            print("Withdrawal successful!")
            self.record_transaction("Withdrawal", amount)
            self.check_balance()
            return True

    # Transfer money to another account
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Invalid transfer amount!")
            return False

        elif receiver is self:
            print("Cannot transfer to the same account!")
            return False

        elif amount > self.__balance:
            print("Insufficient balance!")
            return False

        else:
            # Deduct money from sender
            self.__balance -= amount

            # Add money to receiver
            receiver.__balance += amount

            print("Transfer successful!")

            self.record_transaction("Transfer Sent", amount)
            receiver.record_transaction("Transfer Received", amount)
            
            print("\nSender's balance:")
            self.check_balance()

            print("\nReceiver's balance:")
            receiver.check_balance()

            return True

    def record_transaction(self, transaction_type, amount):
        with open("transactions.txt", "a") as file:
            file.write(f"{self.acc_no},{transaction_type},{amount}\n")




# 2. LOAD ACCOUNTS FROM FILE


def load_accounts():

    # This list will store all account objects
    accounts = []

    try:
        with open("bank_data.txt", "r") as file:

            for line in file:

                # Remove extra spaces and split the data
                parts = line.strip().split(",")

                # Check whether the record has three fields
                if len(parts) != 3:
                    print("Skipping an invalid account record.")
                    continue

                try:
                    name = parts[0]
                    acc_no = parts[1]
                    balance = float(parts[2])

                    # Recreate the account object
                    account = BankAccount(name, acc_no, balance)

                    # Add the object to the list
                    accounts.append(account)

                except ValueError:
                    print("Skipping an account with invalid balance.")

    except FileNotFoundError:
        # A new file will be created when the first account is saved
        print("No saved accounts found. Starting a new system.")

    return accounts


# Load all existing accounts when the program starts
accounts = load_accounts()


# 3. FIND ACCOUNT USING ACCOUNT NUMBER


def find_account(acc_no):

    # Search through every account in the list
    for account in accounts:

        # Compare the account number
        if account.acc_no == acc_no:

            # Return the matching account object
            return account

    # Return None if no account is found
    return None


# 4. SAVE ACCOUNTS TO FILE


def save_accounts():

    # "w" rewrites the file with the latest account data
    with open("bank_data.txt", "w") as file:

        # Save every account in the list
        for account in accounts:

            file.write(
                f"{account.name},{account.acc_no},"
                f"{account.get_balance()}\n"
            )

    print("Account details saved successfully!")


# 5. VIEW SAVED RECORDS


def read_accounts():

    try:
        with open("bank_data.txt", "r") as file:

            data = file.read()

            print("\n----- Saved Bank Accounts -----")

            if data:
                print(data)
            else:
                print("No account records available.")

    except FileNotFoundError:
        print("No saved account records found!")



# 6. CREATE A NEW ACCOUNT


def create_account():

    name = input("Enter account holder's name: ").strip()
    acc_no = input("Create an account number: ").strip()

    # Check for empty input
    if not name or not acc_no:
        print("Name and account number cannot be empty!")
        return

    # Check whether account number already exists
    if find_account(acc_no):
        print("This account number already exists!")
        return

    # Create a new account with zero balance
    account = BankAccount(name, acc_no)

    # Add the new account to the list
    accounts.append(account)

    # Save the updated list
    save_accounts()

    print("New account created successfully!")


# 7. GET VALID ACCOUNT


def get_account():

    # Ask the user for an account number
    acc_no = input("Enter account number: ").strip()

    # Search for that account
    account = find_account(acc_no)

    if account is None:
        print("Account not found!")

    return account

# 8. Transaaction history
def view_transactions():
    try:
        with open("transactions.txt", "r") as file:
            data = file.read()

            print("\n----- Transaction History -----")

            if data:
                print(data)
            else:
                print("No transactions found!")

    except FileNotFoundError:
        print("No transaction records found!")

# 9. MAIN MENU


def main():

    while True:

        print("\n========== BANK MANAGEMENT SYSTEM ==========")

        print("1. Create New Account")
        print("2. View All Account Details")
        print("3. Search Account")
        print("4. Check Balance")
        print("5. Deposit Money")
        print("6. Withdraw Money")
        print("7. Transfer Money")
        print("8. View Saved Records")
        print("9. Transaction History")
        print("10. Exit")

        # Handle invalid menu input
        try:
            choice = int(input("\nEnter your choice: "))

        except ValueError:
            print("Please enter a valid menu choice!")
            continue

        # OPTION 1: Create a new account
        if choice == 1:

            create_account()

        # OPTION 2: View all account details
        elif choice == 2:

            if not accounts:
                print("No accounts available!")

            else:
                for account in accounts:
                    account.show_details()

        # OPTION 3: Search for a specific account
        elif choice == 3:

            account = get_account()

            if account:
                print("Account found!")
                account.show_details()

        # OPTION 4: Check account balance
        elif choice == 4:

            account = get_account()

            if account:
                account.check_balance()

        # OPTION 5: Deposit money
        elif choice == 5:

            account = get_account()

            if account:

                try:
                    amount = float(input("Enter deposit amount: "))

                    # Save only if deposit succeeds
                    if account.deposit(amount):
                        save_accounts()

                except ValueError:
                    print("Please enter a valid amount!")

        # OPTION 6: Withdraw money
        elif choice == 6:

            account = get_account()

            if account:

                try:
                    amount = float(input("Enter withdrawal amount: "))

                    # Save only if withdrawal succeeds
                    if account.withdraw(amount):
                        save_accounts()

                except ValueError:
                    print("Please enter a valid amount!")

        # OPTION 7: Transfer money
        elif choice == 7:

            print("\n----- Sender Account -----")

            sender = get_account()

            if sender:

                print("\n----- Receiver Account -----")

                receiver = get_account()

                if receiver:

                    try:
                        amount = float(
                            input("Enter transfer amount: ")
                        )

                        # Save only if transfer succeeds
                        if sender.transfer(receiver, amount):
                            save_accounts()

                    except ValueError:
                        print("Please enter a valid amount!")

        # OPTION 8: View saved records
        elif choice == 8:

            read_accounts()

        elif choice == 9:

            view_transactions()

        # OPTION 9: Exit the program
        elif choice == 10:

            print("\nThanks for using our banking system!")
            print("Goodbye!")

            break

        else:
            print("Invalid choice! Please select 1-9.")



main()
