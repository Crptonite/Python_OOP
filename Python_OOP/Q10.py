class Student:
  def __init__(self, name, grade):
    self.name = name
    self.__grade = grade
  # instance method
  def show_info(self):
    print(f"Name: {self.name}, Grade: {self.__grade}")
student_1 = Student("Kristabelle", "A")
student_1.show_info()

student_2 = Student("Miracast", "B")
student_2.show_info()