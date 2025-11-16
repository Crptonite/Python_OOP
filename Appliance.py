from abc import ABC, abstractmethod

# Abstract Base Class
class Appliance(ABC):
    def __init__(self, brand, power_rating):
        self.__brand = brand           # Private attribute
        self.power_rating = power_rating

    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

    def show_info(self):
        print(f"Brand: {self.__brand}, Power Rating: {self.power_rating}W")
