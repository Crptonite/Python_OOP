class Food:
  count = 0
  def __init__(self, desc, price):
    self.__desc = desc
    self.__price = price
    Food.count += 1
  # b) Implement the accessor and mutator methods for both attributes.
  # Accessor methods
  def get_desc(self):
    return self.__desc
  def get_price(self):
    return self.__price
  # Mutator (setter) methods
  def set_price(self, price):
    self.__price = price
  def set_desc(self, desc):
    self.__desc = desc
  # c) Implement a method display_info that prints the food description and price in a user-friendly format.
  def display_info(self):
    print(f"Description: {self.__desc}, Price: ${self.__price:.2f}")
  # d) Implement a class method get_food_count that returns the total number of Food instances created.
  @classmethod
  def get_food_count(cls):
    return cls.count
  # e) Implement a method apply_discount that takes a percentage as an argument and reduces the price of the food item by that percentage.
  def apply_discount(self, percentage):
    discount_amount = self.__price * (percentage / 100)
    self.__price -= discount_amount
    return self.__price
  # Initialize and test the Food class

food_item = Food("Pizza", 12.99)
food_item.display_info()
print(f"Total food items created: {Food.get_food_count()}")
  
