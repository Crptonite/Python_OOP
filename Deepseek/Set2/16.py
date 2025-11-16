class Smartphone:
 def take_photo(self):
  self.__open_camera_sensor()
  self.__adjust_focus()
  self.__capture_image()
  print("Photo taken successfully!")

 def __open_camera_sensor(self):
  print("Opening camera sensor...")
 def __adjust_focus(self):
  print("Adjusting focus...")
 def __capture_image(self):
  print("Capturing image...")
  
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass
    
    def display_info(self):
        return f"Area: {self.area():.2f}, Perimeter: {self.perimeter():.2f}"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(Shape):
    def __init__(self, side1, side2, side3):
        self.sides = [side1, side2, side3]
        if not self._is_valid():
            raise ValueError("Invalid triangle sides")
    
    def _is_valid(self):
        a, b, c = self.sides
        return a + b > c and a + c > b and b + c > a
    
    def area(self):
        # Using Heron's formula
        a, b, c = self.sides
        s = self.perimeter() / 2
        return math.sqrt(s * (s - a) * (s - b) * (s - c))
    
    def perimeter(self):
        return sum(self.sides)

# Test
shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 4, 5)]
for shape in shapes:
    print(f"{shape.__class__.__name__}: {shape.display_info()}")