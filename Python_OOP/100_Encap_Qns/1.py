# Write a class BankAccount (in your language of choice) that has a private balance field, and public methods deposit(amount) and withdraw(amount). Ensure that withdraw cannot reduce the balance below zero.

class BankAccount:
  def __init__(self, balance):
    self.__balance = balance
  def deposit(self, amount):
    if amount > 0:
      self.__balance += amount
    else:
      return "Deposit amount must be positive"
  def withdraw(self, amount):
    if amount <=0:
      return "Withdraw amount must be positive"
    
    if amount > self.__balance:
      return "Insufficient funds. Withdrawal denied"
    else:
      self.__balance -= amount
      
  def get_balance(self):
    return self.__balance
  
acc = BankAccount(100)
acc.deposit(50)
print(acc.get_balance())

print(acc.withdraw(200))
acc.withdraw(80)
print(acc.get_balance())
