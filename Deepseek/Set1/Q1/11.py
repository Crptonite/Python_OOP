# Class Attributes

class Student:
  school_name = 'ABC School'
  
  def __init__(self, name, age):
    self.name = name
    self.age = age

s1 = Student("Harry", 12)

# access instance variables
print("Students", s1.name, s1.age)

# access class variable
print('School name:', Student.school_name)

# Modify instance variables
s1.name = 'Jessa'
s1.age = 14
print("Students", s1.name, s1.age)

# Modify Class Attribute
Student.school_name = 'XYZ'
print('School name:', Student.school_name)


