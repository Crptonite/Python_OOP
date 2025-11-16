class Account:
    def __init__(self, acc_number, name, balance=0):
        self.acc_number = acc_number
        self.name = name
        self.balance = balance

    def deposit(self, amt):
        self.balance += amt

    def withdraw(self, amt):
        if amt <= self.balance:
            self.balance -= amt
            return True
        return False


class Bank:
    def __init__(self):
        self.accounts = {}  # acc → Account

    def add_account(self, acc):
        self.accounts[acc.acc_number] = acc

    def transfer(self, from_acc, to_acc, amt):
        if from_acc not in self.accounts or to_acc not in self.accounts:
            return "Account not found"
        if self.accounts[from_acc].withdraw(amt):
            self.accounts[to_acc].deposit(amt)
            return "Transfer successful"
        return "Not enough balance"

    def richest_customer(self):
        if not self.accounts:
            return None
        return max(self.accounts.values(), key=lambda a: a.balance).name


# -------------------- TEST --------------------
if __name__ == "__main__":
    bank = Bank()
    a1 = Account(1, "Alice", 500)
    a2 = Account(2, "Bob", 200)

    bank.add_account(a1)
    bank.add_account(a2)

    print(bank.transfer(1, 2, 150))  # success
    print("Richest:", bank.richest_customer())  # Alice
