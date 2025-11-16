from Appliance import Appliance
class WashingMachine(Appliance):
  def __init__(self, brand, power_rating, load_capacity):
    super().__init__(brand, power_rating)
    self.load_capacity = load_capacity
  def turn_on(self):
    super().turn_on()
    print(f"Washing Machine needs {self.load_capacity} is starting with {self.load_capacity}kg load ...")
  def turn_off(self):
    print("Washing Machine is shutting down")