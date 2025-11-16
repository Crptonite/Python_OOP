class Duck:
  def quack(self):
    print("Quack! Quack!")
class Person:
  def quack(self):
    print("I’m pretending to be a duck. Quack!")
def make_it_quack(thing):
  thing.quack()
duck = Duck()
person = Person()
make_it_quack(duck)
make_it_quack(person)




# Example duck and person are different objects but both has quack() method, thus Python accepts both objects into the function