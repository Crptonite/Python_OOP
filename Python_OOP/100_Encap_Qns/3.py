import json
from datetime import datetime


class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.__balance = balance               # private balance
        self.logs = {}                         # dictionary for logs
        self.tx_id = 1                         # transaction counter

    def __timestamp(self):
        """Return current time as string."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def __add_log(self, action, amount, status):
        """Save a transaction log entry."""
        self.logs[self.tx_id] = {
            "timestamp": self.__timestamp(),
            "account_number": self.account_number,
            "action": action,
            "amount": amount,
            "balance_after": self.__balance,
            "status": status,
        }
        self.tx_id += 1

    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be positive.")

            self.__balance += amount
            self.__add_log("DEPOSIT", amount, "SUCCESS")

        except ValueError as e:
            self.__add_log("DEPOSIT", amount, f"FAILED: {e}")
            return str(e)

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdraw amount must be positive.")

            if amount > self.__balance:
                raise ValueError("Insufficient funds. Withdrawal denied.")

            self.__balance -= amount
            self.__add_log("WITHDRAW", amount, "SUCCESS")

        except ValueError as e:
            self.__add_log("WITHDRAW", amount, f"FAILED: {e}")
            return str(e)

    def apply_interest(self, rate):
        """Apply interest to the account balance."""
        try:
            if rate < 0:
                raise ValueError("Interest rate cannot be negative.")

            interest_amount = self.__balance * (rate / 100)
            self.__balance += interest_amount

            self.__add_log("INTEREST", interest_amount, "SUCCESS")

        except ValueError as e:
            self.__add_log("INTEREST", rate, f"FAILED: {e}")
            return str(e)

    def save_logs_to_json(self, filename="transaction_logs.json"):
        """Save logs dictionary to a JSON file."""
        try:
            with open(filename, "w") as f:
                json.dump(self.logs, f, indent=4)
            return "Logs saved successfully."
        except Exception as e:
            return f"Error saving logs: {e}"

    def get_balance(self):
        return self.__balance

    def get_logs(self):
        return self.logs
acc = BankAccount("ACC12345", 500)

acc.deposit(200)
acc.withdraw(100)
acc.withdraw(999)        # fail
acc.apply_interest(5)    # 5% interest
acc.deposit(-10)         # fail

print("Final Balance:", acc.get_balance())
print("\nSaving logs...")
print(acc.save_logs_to_json())

print("\nLogs:")
for tx, info in acc.get_logs().items():
    print(tx, info)
