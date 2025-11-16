# Method Overridng

class Vehicle:
  def __init__(self, brand):
    self.brand = brand
  def start_engine(self):
    print(f"The {self.brand} vehicle engine starts with a rumble.")
  
  def stop_engine(self):
    print(f"The {self.brand} vehicle engine stops")
    
class Car(Vehicle):
  def __init__(self, brand, passengers):
    Vehicle.__init__(self, brand) # Calling base class constructor
    self.passengers = passengers
  def start_engine(self):
    print(f"The {self.brand} car starts smoothly and can carry {self.passengers}")
  def stop_engine(self):
    print(f"The {self.brand} car engine shuts down after dropping {self.passengers}")

class Motorcycle(Vehicle):
  def __init__(self, brand, petrol_type):
    Vehicle.__init__(self, brand)
    self.petrol_type = petrol_type
  def start_engine(self):
    print(f"The {self.brand} motorcycle engine roars to life using {self.petrol_type} petrol")
  def stop_engine(self):
    print(f"The {self.brand} motorcycle engine stops with a soft rumble")
    
class ElectricCar(Vehicle):
  def __init__(self, brand, max_distance):
    Vehicle.__init__(self, brand)
    self.max_distance = max_distance
  def start_engine(self):
    print(f"The {self.brand} electric car powers up silently with a max range {self.max_distance}")
  def stop_engine(self):
    print(f"The {self.brand} electric car powers down silently after a long drive.")

# 2 Positional Arguement
car = Car("Toyota", 5)
motorcycle = Motorcycle("Yamaha", "unleaded")
electric_car = ElectricCar("Tesla", 450)


car.start_engine()
motorcycle.start_engine()
electric_car.start_engine()