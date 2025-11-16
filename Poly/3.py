# With Inheritance
class Vehicle:
  def __init__(self, name):
    self.name = name
  def start(self):
    print(f"{self.name} started.")
# Child classes reuse Vehicle's code
class Car(Vehicle):
  def honk(self):
    print(f"{self.name} says. Beep!")
class Truck(Vehicle):
  def load_cargo(self):
    print(f"{self.name} is loading cargo")
    
car = Car("Toyota")
truck = Truck("Volvo")

car.start()
truck.start()
  
car.honk()
truck.load_cargo()