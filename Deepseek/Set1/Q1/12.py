class Student:
  # class variable
  school_name = 'ABC School'
  
  # constructor
  def __init__(self, name, age):
    self.name = name
    self.age = age
  def show(self):
    # access instance and class attributes
    print('Student', self.name, self.age, Student.school_name)
  # instance method
  def show(self):
    print(f'Student', self.name, self.age, Student.school_name)
  
  def change_age(self, new_age):
    # modify instance variable
    self.age = new_age  
  
  #class method
  @classmethod
  def modify_school_name(cls, new_name):
    cls.school_name = new_name

s1 = Student("Harry", 12)

s1.show()
s1.change_age(14)

# Modify Class Attribute
Student.school_name = 'XYZ'
print('School name:', Student.school_name)

s1.show()