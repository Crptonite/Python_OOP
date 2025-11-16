class Vehicle: # Grandparent
  def __init__(self, brand):
    self.brand = brand
  def start(self):
    print(f"{self.brand} vehicle is starting")
class Car(Vehicle): # Parent
  def __init__(self, brand, luxury_level):
    super().__init__(brand)
    self.__luxury_level = luxury_level
  def drive(self):
    print(f"Driving the {self.brand}")
class SportsCar(Car): # Child
  def __init__(self, brand, luxury_level, top_speed):
    super().__init__(brand, luxury_level)
    self.top_speed = top_speed
  def race(self):
    print(f"Racing at {self.top_speed} mph!")

