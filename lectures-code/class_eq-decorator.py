class Student:
  def __init__(self, name, student_id):
    self.name = name
    self.student_id = student_id
  def __str__(self):
    return f"Student(Name: {self.name}, ID: {self.student_id})"
  def __eq__(self, other):
    # First if the other object is the instance of the student class
    if not isinstance(other, Student):
      return NotImplemented
    # Compare based on the student_id attribute
    return self.student_id == other.student_id
# 1. Students with the same ID but different names
student1 = Student("Alice", 1)
student2 = Student("Alice", 1)
print(f"Student 1: {student1}")
print(f"Student 2: {student2}")
print(f"1 == 2? {student1 == student2}") # Output: True

#2. Students with the same ID but different names
student3 = Student("Bob", 2)
student4 = Student("Robert", 2)
print(f"\nStudent 3: {student3}")
print(f"Student 4: {student4}")
print(f"3 == 4? {student3 == student4}")
# 3. Students with different IDs
student5 = Student("Charlie", 3)
student6 = Student("David", 4)
print(f"\nStudent 5: {student5}")
print(f"Student 6: {student6}")
print(f"5 == 6? {student5 == student6}") # Output: False