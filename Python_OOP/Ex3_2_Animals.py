class LivingThing:
  def describe(self):
   print("I am a living thing")
class Animal(LivingThing):
  def describe(self):
    print("I am an animal. I can move and eat.")
class Mammal(Animal):
  def describe(self):
    print("I am a mammal. I give birth to young and have fur.")
class Dog(Mammal):
  def describe(self):
    print("I am a dog. I bark and I am loyal.")

print(Dog(Mammal))