class Smartphone:
  count = 0
  def __init__(self, brand, model):
    self.__brand = brand
    self.__model = model
    # Increment the smartphone count whenever a new instance is created
    Smartphone.count += 1
  
  # Accessor methods
  def get_brand(self):
    return self.__brand
  def get_model(self):
    return self.__brand
  
  # Mutator (setter) methods
  
  def set_brand(self, brand):
    self.__brand = brand