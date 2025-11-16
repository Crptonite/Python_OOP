from abc import ABC, abstractmethod

class Payment(ABC):
  def __init__(self, amount):
    self.amount = amount
  @abstractmethod
  def validate(self):
    pass 
  
  @abstractmethod
  def pay(self):
    pass # abstract method
  def show_amount(self):
    print(f"Your amount: {self.amount}")