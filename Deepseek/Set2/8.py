class Flyable:
  def fly(self):
    return "I can fly!"

class Swimmable:
  def swim(self):
    return "I can swim"
  
class Runnable:
  def run(self): return "I can run!"

class Duck(Flyable, Swimmable, Runnable):
  def __init__(self, name):
    self.name = name
  def quack(self):
    return "Quack! Quack!"

class Penguin(Swimmable, Runnable):
  def __init__(self, name):
    self.name = name
  def slide(self):
    return "I can slide on ice!"
  
# Test
donald = Duck("Donald")
print(donald.fly())    # I can fly!
print(donald.swim())    # I can swim!
print(donald.run())
print(donald.quack())  # Quack! Quack!

penguin = Penguin("Penny")
print(penguin.swim())
print(penguin.slide())

