# 🧩 What encapsulation means

# Encapsulation is the OOP concept of bundling data (attributes) and methods (functions) that operate on that data inside a single unit (a class).
class Payment:
  def __init__(self, amount):
    self.__amount = amount
  def pay(self):
    return f"Processing payment of ${self.__amount}"
# subclass
class CreditCardPayment(Payment):
  def __init__(self, amount, card_no):
    super().__init__(amount)
    self.__card_no = card_no
  def pay(self):
    return f"{super().pay()} using card {self.__card_no}"
  
  
class Animal:
  def __init__(self, name, species):
    self.name = name
    self.species = species
  def make_sound(self):
    print(f"{self.name} makes a generic animal sound.")


# Creating objects or methods
payment1 = CreditCardPayment(100, "1234-5678-9012-3456")
print(payment1.pay())

dog = Animal("Buddy", "Dog")
dog.make_sound()