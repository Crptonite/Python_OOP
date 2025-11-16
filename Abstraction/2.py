# Appliance

from abc import ABC, abstractmethod
class Appliance(ABC):
  @abstractmethod
  def turn_on(self):
    pass
  
# Subclass 1
class WashingMachine(Appliance):
  def turn_on(self):
    print("WashingMachine is now running a wash cycle.")
  def turn_off(self):
    print("Shut down")
# Subclass 2
class Refrigerator(Appliance):
  def turn_on(self):
    print("Refrigerator is now cooling.")
  
  def turn_off(self):
    print("Shutting down")

# Instantiate and test
ww = WashingMachine()
fridge = Refrigerator()

ww.turn_on()
fridge.turn_on()

# Instantiate and test 
# ww = WashingMachine()
# fridge = Refrigerator()

# ww.turn_off()
# fridge.turn_off()