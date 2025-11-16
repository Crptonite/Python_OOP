from abc import ABC, abstractmethod

class Shape(ABC):
  @abstractmethod
  def name(self):
    pass
  @abstractmethod
  def area(self):
    pass

class Circle(Shape):
  def __init__(self, radius):
    self._radius = radius
  @property
  def name(self):
    return "Circle"
  def area(self):
    return 3.14 * self._radius ** 2
  
class Square(Shape):
  def __init__(self, side):
    self._side = side
  @property
  
  def name(self):
    return "Square"
  
  def area(self):
    return self._side ** 2

# Example usage:
if __name__ == "__main__":
  shapes = [Circle(5), Square(4)]
  shapes = [Circle(6), Square(4)]
  
  for shape in shapes:
    print(f"{shape.name} Area: {shape.area()}")
    
    