class BankAccount:
    def __init__(self, account_number, initial_balance):
        self.__account_number = account_number  # Private attribute
        self.__balance = initial_balance        # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            print("Insufficient funds.")

    def get_balance(self):
        return self.__balance

# Creating an instance of BankAccount
my_account = BankAccount("12345", 1000)

# Attempting to directly access private attributes (will result in an AttributeError in Python after name mangling)
# print(my_account.__balance) # This would typically raise an error in strict OOP languages

# Accessing attributes and methods through public methods
print(f"Current balance: {my_account.get_balance()}")
my_account.deposit(500)
my_account.withdraw(200)
my_account.withdraw(2000) # Attempt to withdraw more than available

