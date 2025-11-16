class Account:
  bank_name = "Global Bank"
  def __init__(self, account_number, owner, balance=0):
    self.__account_number = account_number # Private Attribute
    self.__owner = owner
    self.__balance = balance
  # Getter for balance
  def get_balance(self):
    return self.__balance
  # Setter for balance validation
  def set_balance(self, amount):
    if amount >=0:
      self.__balance = amount
    else: 
      print("Invalid balance amount!")

  
  # Deposit method
  def deposit(self, amount):
    if amount >= 0:
      self.__balance += amount
      print(f"Deposited: {amount}. New balance: {self.__balance}")
    else: 
      print("Deposit amount must be positive")
  # Withdraw method
  def withdraw(self, amount):
    if 0< amount <= self.__balance:
      self.__balance -= amount 
      print(f"Withdrew {amount}. New balance: {self.__balance}")
    else: 
      print("Insufficient funds or invalid amount.")
      
  # Class Method
  @classmethod
  def get_bank_name(cls):
    return cls.bank_name
  # Static method
  @staticmethod
  def bank_policy():
    return "Minimum balance must be $100."
  
# Subclass with overridden method
class SavingsAccount(Account):
  def __init__(self, account_number, owner, balance=0, interest_rate=0.02):
    super().__init__(account_number, owner, balance)
    self.interest_rate = interest_rate
  def apply_interest(self):
    interest = self.get_balance() * self.interest_rate
    self.deposit(interest)
    print(f"Interest of {interest} applied")
    
# Instantiate and use classes
acc1 = SavingsAccount("123456", "Alice", 1000)
print("Bank", acc1.get_bank_name())
print("Initial Balance", acc1.get_balance())

acc1.deposit(500)
acc1.withdraw(200)
acc1.apply_interest()

print("Final Balance:", acc1.get_balance())
print("Bank Policy:", Account.bank_policy())