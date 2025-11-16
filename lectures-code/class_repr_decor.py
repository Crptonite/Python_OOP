class Point:
  def __init__(self, x, y):
    self.x = x
    self.y = y
  def __repr__(self):
    return f"Point(x={self.x}, y={self.y})"
  def __str__(self):
    return f"Point(x={self.x}, y={self.y})"
# Create a few Point objects
p1 = Point(1,2)
p2 = Point(3, 4)
p3 = Point(5, 6)

# Store them in a list
points = [p1, p2, p3]
print("List of points:", points)
# Print the list directly
print("repr(p1)", repr(p1))
print("str(p1)", repr(p1))

# Using print(): (1, 2)
# List of points: [Point(x=1, y=2), Point(x=3, y=4)]
# repr(p1): Point(x=1, y=2)
# str(p1): (1, 2)

