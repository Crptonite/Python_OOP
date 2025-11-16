# Mage.py
from Character import Character

class Mage(Character):
    def __init__(self, name, hp, attack_power):
        super().__init__(name, hp, attack_power)

    def attack(self, target):
        damage = 0.8 * self.get_attack_power()
        print(f"{self.get_name()} attacks {target.get_name()} for {damage} damage!")
        target.take_damage(damage)

    def special_move(self, target):
        damage = 2.0 * self.get_attack_power()
        print(f"{self.get_name()} casts Fireball on {target.get_name()} for {damage} damage!")
        target.take_damage(damage)
        # Loses 10 HP
        self.take_damage(10)
        print(f"{self.get_name()} loses 10 HP from Fireball energy drain!")
