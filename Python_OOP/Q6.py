# Built in decorators for methods
# self is the conventional first argument for instance methods, and it refers to the instance (object) of the class.
# cls is the conventional first argument for class methods, and it refers to the class itself.
class Circle:
  def __init__(self, radius):
    self.radius = radius
  @property
  def area(self):
    return 3.14 * (self.radius **2)
  @classmethod
  def from_diameter(cls, diameter):
    return cls(diameter / 2)
  @staticmethod
  def pi():
    return 3.14