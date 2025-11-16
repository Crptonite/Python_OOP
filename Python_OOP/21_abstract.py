from abc import ABC, abstractmethod
import math
class Shape(ABC):
  # Abstract method
  @abstractmethod
  def area(self):
    """
    Abstract base class for geometric shapes.
    Must be implemented by concrete subclasses to calculate area.
    """
    pass
  def describe(self):
    print(f"This is a {self.__class__.__name__} shape.")

class Circle(Shape):
  def __init__(self, radius):
    if radius <= 0:
      raise ValueError("Radius must be positive.")
    self.radius = radius
  def area(self):
    return math.pi * (self.radius ** 2)

class Rectangle(Shape):
  def __init__(self, width, height):
    if width <=0 or height <= 0:
      raise ValueError("Width and height must be positive.")
    self.width = width
    self.height = height
  def area(self):
    return self.width * self.height

# Example usage
if __name__ == "__main__":
  circle = Circle(10)
  shapes = [Circle(5), Rectangle(4, 6)]
  for shape in shapes:
    shape.describe()
    print(f"Area: {shape.area()}")
  print(f"Circle area with radius {circle.radius}: {circle.area()}")