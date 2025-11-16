from abc import ABC, abstractmethod

class Character(ABC):
  def __init__(self, name, hp, attack_power):
    self.__name = name
    self.__hp = hp
    self.__attack_power = attack_power
  # Accessors
  def get_name(self):
    return self.__name
  def get_hp(self):
    return self.__hp
  def get_attack_power(self):
    return self.__attack_power
  # Mutators
  def set_name(self, name):
    self.__name = name
  def set_hp(self, hp):
    self.__hp = hp
  
  def set_attack_power(self, attack_power):
    self.__attack_power = attack_power
    
  
  # ----- Common Methods -----
  def is_alive(self):
      return self.__hp > 0

  def take_damage(self, amount):
      self.__hp -= amount
      if self.__hp < 0:
          self.__hp = 0

  def display_status(self):
      print(f"{self.__name} HP: {self.__hp}")

  # ----- Abstract Methods -----
  @abstractmethod
  def attack(self, target):
      pass

  @abstractmethod
  def special_move(self, target):
      pass