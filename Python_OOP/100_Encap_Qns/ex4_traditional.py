class Student: 
  def __init__(self, name):
    self.__name = name
  @property
  def name(self):
    return self.__name
  @name.setter
  def name(self, name):
    self.__name = name
    
s = Student("Alice")
print(s.name)      # → calls getter behind the scenes
s.name = "Bob"     # → calls setter behind the scenes
print(s.name)

class Student: 
  def __init__(self, name):
    self.__name = name
  def get_name(self):
    return self.__name
  def set_name(self, name):
    self.__name = name 
    
stud = Student("Alice")
stud.set_name("Bob")
print(stud.get_name())