# import random

# from Warrior import Warrior
# from Mage import Mage

# def main():
#   warrior = Warrior("Thorn", 100, 20)
#   mage = Mage("Lyla", 80, 25)
#   attacker = warrior
#   defender = mage
#   print("=== Battle Start! ===")
#   # Battle loop
#   while warrior.is_alive() and mage.is_alive():
#     action = random.choice(["attack", "special_move"]) ])
    

class A: 
  def __init__(self):
    pass
  def set_name(self, name, a, b, c=10):
    self.name = name
    self.a = a
    self.b = b
    self.c = c 
  def show_info(self):
    print(self.name, self.a, self.b, self.c)

class B(A):
  def __init__(self):
    super().__init__()
  
  def get_name(self):
    super().show_info()
dog = B()
dog.set_name("dog", 1, 2, 3)

print(dog.name)  # dog
print(dog.a)     # 1
print(dog.b)     # 2
print(dog.c)     # 3
print(dog.get_name())  # dog 1 2 3
 

# Method Resolution Order (MRO)
# DBCA


# Class and Public attribute for count

# Multiple Inheritance


# Dict add things inside

# Class Qualifier
# Reference using Class Attribute

isinstance = isinstance(dog, A)
print(isinstance)  # True


class Animal:
  def __init__(self):
    pass
  
class Dog(Animal):
  def __init__(self):
    super().__init__()
class Cat(Animal):
  def __init__(self):
    super().__init__()
    
class Puppy(Dog, Cat):
  def __init__(self):
    super().__init__()
puppy = Puppy()
print(isinstance(puppy, Dog))  # True









# Dictionary Methods
# Static Methods are used for validation
