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
    
