# Create a BankAccount class with the following attributes:
#  owner (public attribute), __balance (private attribute)
#  Create an __init__ method to initialize the attributes:
#  balance parameter with default value of 0
#  Use an @propertydecorator for balance to make it read-only
#  Add in the following methods:
#  deposit(self, amount) – instance method to add money to the 
# balance
#  withdraw(self, amount) – instance method to deduct money 
# only if balance is not lesser than amount
#  Create a main program that will create two BankAccount objects 
# for two owners, Alice and Bob, as shown in the sample output.

class BankAccount:
  def __init__ (self, owner, balance=0):
    self.owner = owner
    self.__balance = balance
# property for balance read-only
# public attribute
  @property
  def balance(self):
    return self.get_balance
  # private method to get balance
  def get_balance(self):
    return self.get_balance
  def deposit(self, amount):
    if amount > 0:
      self.__balance += amount
      print(f"Deposited: {amount}. New balance: {self.__balance}")
  def withdraw(self, amount):
     if amount > 0 and amount <= self.__balance:
      self.__balance -= amount
      print(f"Withdrew: {amount}. New balance: {self.__balance}")
# test program
account_1 = BankAccount("Alice", 1000)
account_2 = BankAccount("Bob", 500)

print(f"Owner: {account_1.owner}, Balance: {account_1.balance}")
print(f"Owner: {account_2.owner}, Balance: {account_2.balance}")
