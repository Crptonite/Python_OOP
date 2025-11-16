class Person:
  def __init__(self, name, age):
    self.name = name
    self.__age = age
  def show_info(self):
    print(f"Name: {self.name}")
    print(f"Age: {self.__age}")
person_1 = Person("Alice", 30)
# accessing public attribute

print(person_1.name)
# accessing private attribute directly
print(person_1._Person__age)  # prints 30
# accessing private attribute via method
print(person_1.show_info())