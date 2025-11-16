class BankAccount:
  def __init__(self, account_number, account_holder, balance=0):
    self.account_number = account_number
    self.account_holder = account_holder
    self._balance = balance  # protected attribute
  account_1 = BankAccount(123456789, "Krista", 5000, "Savings")
  account_2 = BankAccount(987654321, "Mira", 15000 "Current")
  
  def deposit(self, amount):
    if amount > 0:
      self._balance += amount
      print(f"Deposited: {amount}. New balance: {self._balance}")