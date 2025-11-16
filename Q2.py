class Person:
    def __init__(self, name, age, salary):
        self.__name = name
        self.__age = age
        self.__base_salary = salary  # private attribute 

    def show_info(self, name, age):
      self.__name = name
      self.__age = age  
    def calculate_income(self, bonus):
      return self.__base_salary
class Student(Person):
  def __init__(self, name, age, base_salary, scholarship_amount):
    super().__init__(name, age, base_salary)
    self.__scholarship = scholarship_amount
  def show_student_info(self, name, age):
    super().show_info(name, age)
  def calculate_income(self, bonus):
    base = super().calculate_income(bonus) + self.__scholarship
    return base

class Lecturer(Person):
  def __init__(self, name, age, base_salary, teaching_hours):
    super().__init__(name, age, base_salary)
    self.__teaching_hours = teaching_hours
  def show_info(self):
    return super().show_info()
  def calculate_income(self):
    base = super().calculate_income()
    if self.__teaching_hours > 40:
      return base * 1.1
    else: 
      return base
# test program
student = Student("Alice", 20, 5000, 1000)
student.show_student_info("Alice", 20)
print("Student Income:", student.calculate_income(0))
lecturer = Lecturer("Bob", 45, 8000, 45)
lecturer.show_info()
print("Lecturer Income:", lecturer.calculate_income())
