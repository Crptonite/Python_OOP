class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance        # private balance
        self.logs = {}                  # dictionary to store logs
        self.tx_id = 1                  # transaction counter

    def __add_log(self, action, amount, status):
        """Internal method to save log entries"""
        self.logs[self.tx_id] = {
            "action": action,
            "amount": amount,
            "balance_after": self.__balance,
            "status": status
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

    def get_balance(self):
        return self.__balance

    def get_logs(self):
        return self.logs


acc = BankAccount(100)

acc.deposit(50)
acc.withdraw(30)
acc.withdraw(200)   # failed withdraw
acc.deposit(-20)    # failed deposit

print("Final Balance:", acc.get_balance())
print("\nTransaction Logs:")
for tx, info in acc.get_logs().items():
    print(tx, info)
