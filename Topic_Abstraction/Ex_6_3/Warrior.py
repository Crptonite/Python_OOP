# Warrior.py
from Character import Character

class Warrior(Character):
    def __init__(self, name, hp, attack_power):
        super().__init__(name, hp, attack_power)

    def attack(self, target):
        damage = 1.0 * self.get_attack_power()
        print(f"{self.get_name()} attacks {target.get_name()} for {damage} damage!")
        target.take_damage(damage)

    def special_move(self, target):
        damage = 1.5 * self.get_attack_power()
        print(f"{self.get_name()} uses Power Slash on {target.get_name()} for {damage} damage!")
        target.take_damage(damage)
        # Loses 15 HP
        self.take_damage(15)
        print(f"{self.get_name()} loses 15 HP due to recoil from Power Slash!")

