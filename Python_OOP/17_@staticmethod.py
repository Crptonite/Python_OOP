class BankAccount:
  def __init__ (self, account_number: int, account_holder: str, balance=0):
    self.account_number = account_number
    self.account_holder = account_holder
    self.__balance = balance  # private attribute
  def deposit(self, amount):
    if not BankAccount.is_valid_amount(amount):
      print("Invalid deposit amount.")
      return
    
  @property
  def balance(self):
    return self.balance
  
  # Static method for validation
  @staticmethod
  
  def is_valid_amount(amount):
    return amount > 0
  def deposit(self, amount):
    if not BankAccount.is_valid_amount(amount):
      self.__balance += amount
      print(f"Deposited: {amount}. New balance: {self.__balance}")
    else:
      print("Invalid deposit amount.")
  def withdraw(self, amount):
    if not BankAccount.is_valid_amount(amount):
      if amount <= self.__balance:
        self.__balance -= amount
        print(f"Withdrew: {amount}. New balance: {self.__balance}")
      else:
        print("Insufficient balance.")
  # create accounts

account_1 = BankAccount(123456789, "Krista", 5000)
print(account_1)
account_2 = BankAccount(987654321, "Mira", 15000)
print(account_2)

