from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, amount):
        self.__amount = amount  # private attribute (data abstraction)

    @abstractmethod
    def validate(self):
        pass  # abstract method

    @abstractmethod
    def pay(self):
        pass  # abstract method

    def show_amount(self):
        print(f"Payment amount: ${self.__amount:.2f}")
