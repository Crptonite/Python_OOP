# Implement operator overloading for a class Vector such that v1 + v2 adds their coordinates.
class Vector:
  def __init__(self, x, y):
    self.x = x
    self.y = y
  
  # Overload the + operator
  def __add__(self, other):
    if isinstance(other, Vector):
      return Vector(self.x + other.x, self.y + other.y)
    return NotImplemented
  
  # For printing
  def __repr__(self):
    return f"Vector({self.x}, {self.y})"
  def __sub__(self, other):
    if not isinstance(other, Vector):
      return NotImplemented
  
    new_x = self.x - other.x
    new_y = self.y - other.y
    
    # Returns a NEW Vector
    return Vector(new_x, new_y)
  
# Example usage:
v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2

v4 = v1-v2
print(v3)
print(v4)