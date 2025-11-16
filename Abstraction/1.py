from abc import ABC, abstractmethod
class Animal(ABC):
  @abstractmethod
  def make_sound(self): 
    return "bark"
class Dog(Animal):
  def make_sound(self):
    print("Bark")

class Vehicle(ABC):
  @abstractmethod
  def start_engine(self):
    pass

def start_presentation(speaker):
  try:
    speaker.make_sound()
  except AttributeError:
    print("Wrong method")
a = Dog()
a.make_sound()

b = Vehicle()
start_presentation(b)