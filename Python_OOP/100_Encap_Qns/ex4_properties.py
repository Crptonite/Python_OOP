class Student:
  def __init__(self, name):
    self.__name = name
  def get_name(self):
    return self.__name
  def set_name(self, name):
    self.__name = name 
s=Student("Alice")
print(s.get_name())
s.set_name("Bob")
print(s.get_name())