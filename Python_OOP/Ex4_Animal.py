class Animal:
  def __init__(self, name):
    self.name = name
  def make_sound(self):
    print(f"{self.name} makes a sound")
class Swimmable:
  def swim(self):
    return f"{self.name} swims"
class Duck(Animal, Swimmable):
  def fly(self):
    print(f"{self.name} flies")
class Penguin(Animal, Swimmable):
  def swim(self):   
    print(f"{super().swim()} underwater")
    
d = Duck("Donald")
d.make_sound()
print(d.swim())
d.fly()

p = Penguin("Penny")
p.make_sound()
p.swim()

