# Exercise: Create Student Class
#  Create a Student class with the following attributes:
#  name (public attribute), __grade (private attribute)
#  Create an __init__ method to initialize the attributes
#  Create a show_info() method in Student class to print 
# according to the sample output below:
#  Name: Kristabelle, Grade: A
#  Name: Miracast, Grade: B
#  Then create two objects that takes in the following:
#  name
#  Kristabelle
#  grade
#  A
#  Miracast
#  B

class Student:
  def __init__(self, name, grade):
    self.name = name
    self.__grade = grade
    
    # instance method
  def show_info(self):
    print(f"Name: {self.name}")
    print(f"Grade: {self.__grade}")
    
student_1 = Student("Kristabelle", "A")
student_2 = Student("Miracast", "B")

student_1.show_info()
student_2.show_info()