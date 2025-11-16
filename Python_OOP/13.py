class Food:
  def __init__(self, name, secret_receipe, category="Snack"):
    self.name = name
    self.category = category
    self.__secret_receipe = secret_receipe
  def update_receipe(self, new_receipe):
    self.__secret_receipe = new_receipe
  
  def reveal_receipe(self):
    return self.__secret_receipe
  
food_1 = Food("Pizza", "Cheese Blend", "Main Course")
food_1.name = "Veggie Pizza"
food_1.update_receipe("Vegan Cheese Blend")
food_1.reveal_receipe()


class Phone:
  def __init__(self, screen_size, storage, battery_level, brand="Generic"):
    self.screen_size = screen_size
    self.storage = storage
    self.brand = brand
    self.__battery_level = battery_level
  def update_battery_level(self, battery_level):
    self.__battery_level = battery_level
  def show_phone_info(self):
    return f"Brand: {self.brand}, Screen Size: {self.screen_size}, Storage: {self.storage}, Battery Level: {self.__battery_level}"
phone_1= Phone("6.5 inches", "128GB", "80%")
phone_1.show_phone_info()
phone_1.update_battery_level("90%")
phone_1.show_phone_info()
  