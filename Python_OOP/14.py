# class definition
class Circle:
 def __init__(self, radius):
  self.__radius = radius
 @property
 def radius(self):
  return self.__radius
 @radius.setter
 def radius(self, new_radius):
  self.__radius = new_radius

#  Encapsulation
#  __radius is private and cannot be accessed directly using 
# circle_1.__radius from outside the class.
#  radius() is decorated with @property, so __radius can be accessed 
# directly from outside the class using circle_1.radius.
 def area(self):
  return 3.14 * (self.__radius ** 2)
 # test program
circle_1 = Circle(5)
print(circle_1.radius)
circle_1.radius = 10
print(circle_1.radius)
print(circle_1.area())