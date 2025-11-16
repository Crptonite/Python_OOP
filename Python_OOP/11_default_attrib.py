#  Create a Car class with the following attributes:
#  brand (public attribute), color (public attribute), 
# __engine_number (private attribute)
#  Create an __init__ method to initialize the attributes:
#  color parameter with default value of "Black"
#  Create a show_car_info() method in Car class to return 
# according to the sample output below:
#  Brand: Toyota, Color: Black, Engine Number: 12345
#  Brand: BMW, Color: Red, Engine Number: 67890
#  Then create two objects that takes in the following

class Car:
  def __init__(self, brand, engine_number, color='Black'):
    self.brand = brand
    self.color = color
    self.__engine_number = engine_number
  def show_car_info(self):
    return f"Brand: {self.brand}, Color: {self.color}, Engine Number: {self.__engine_number}"
car_1 = Car("Toyota", "12345")
car_2 = Car("BMW", "67890", "Red")
print(car_1.show_car_info())
print(car_2.show_car_info())