class LivingThing:
  def __init__(self, name, lifespan):
    self.name = name
    self.lifespan = lifespan
    self.is_alive = True
  def die(self):
    self.is_alive = False
    return f"{self.name} has died"
  def breathe(self):
    return f"{self.name} is breathing"
class Animal(LivingThing):
  def __init__(self, name, lifespan):
    super().__init__(name, lifespan)
    self.diet = diet  # carnivore, herbivore, omnivore
  def move(self):
    return f"{self.name} is moving"
  def eat(self):
    return f"{self.name} is eating ({self.diet})"

class Mammal(Animal):
  def __init__(self, name, lifespan, diet, gestation_period):
    super().__init__(name, lifespan, diet)
    self.gestation_period = gestation_period
    self.has_fur = True
    self.warm_blooded = True
  def give_birth(self):
    return f"{self.name} gives birth after {self.gestation_period} months"
  def produce_milk(self):
    return f"{self.name} is producing milk for young"

class Dog(Mammal):
  def __init__(self, name, lifespan, breed):
    super().__init__(name, lifespan, "carnivore", 2)
    self.breed = breed
    self.species = "Felis catus"
  def meow(self):
    return f"{self.name} says: Meow!"
  def scratch(self):
    return f"{self.name} is scratching the furniture"

class Labrador(Dog):
  def __init__(self, name, color="yellow"):
    super().__init__(name, 12, "Labrador Retriever")
    self.color = color
    self.retrieving_ability = "excellent"
  def swim(self):
    return f"{self.name} is swimming happily"
  def retrieve(self, item):
    return f"{self.name} retrieves the {item} perfectly"

class Cat(Mammal):
  def __init__(self, name, lifespan, breed):
    super().__init__(name, lifespan, "carnivore", 2)
    self.breed = breed
    self.species = "Fecies Catus"