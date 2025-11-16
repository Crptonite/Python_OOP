# Create a BankAccount class with private attributes __account_number, __balance, and public methods to deposit, withdraw, and check balance.


class BankAccount:
  def __init__(self, account_number, balance):
    self.__account_number = account_number
    self.__balance = balance
  def deposit(self, amount):
    if amount > 0:
      self.__balance += amount
      return True
    return False
  def withdraw(self, amount):
    if 0 < amount <= self.__balance:
      self.__balance -= amount
      return True
    return False
  def get_balance(self):
    return self.__balance
  def get_account_number(self):
    return self.__balance
  
  def __str__(self):
    return f"Account {self.__account_number}: Balance: ${self.__balance:.2f}"
  
# Test
account = BankAccount("123456", 1000)
account.deposit(500)
account.withdraw(200)
print(account)