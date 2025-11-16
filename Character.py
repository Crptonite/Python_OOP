from abc import ABC, abstractmethod

class Character(ABC):
    def __init__(self, name, hp, attack_power):
        self.__name = name
        self.__hp = hp
        self.__attack_power = attack_power

    @abstractmethod
    def attack(self, target):
        pass

    @abstractmethod
    def special_move(self, target):
        pass

    def is_alive(self):
        return self.__hp > 0

    def take_damage(self, amount):
        self.__hp -= amount
        if self.__hp <= 0:
            self.__hp = 0
        print(f"{self.__name} takes {amount} damage!")

    def display_status(self):
        print(f"{self.__name}: {self.__hp} HP")

    def get_name(self):
        return self.__name

    def get_hp(self):
        return self.__hp

    def get_attack_power(self):
        return self.__attack_power

    def set_hp(self, amount):
        self.__hp -= amount
        if self.__hp <= 0:
            self.__hp = 0
