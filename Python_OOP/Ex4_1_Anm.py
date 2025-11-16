class Animal:
  def __init__(self, name):
    self.__name = name
  def make_sound(self):
    print(f"{self.__name} makes a sound")
    
class Dog(Animal): # Child class
  def __init__(self, name, breed):
    super().__init__(name)
    self.__breed = breed
    
    
class Animal:
def __init__(self, name, species):
self.name = name
self.species = species
def make_sound(self):
print(f"{self.name} makes a generic animal sound.")