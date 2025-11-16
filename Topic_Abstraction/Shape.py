from abc import ABC, abstractmethod

# Abstract Base Class
class Shape(ABC):
  @abstractmethod
  def area(self):
    pass
  @abstractmethod
  def perimeter(self):
    pass
  