from Character import Character

class Warrior(Character):
    def attack(self, target):
        damage = self.get_attack_power() * 1.0
        print(f"{self.get_name()} attacks {target.get_name()} with a sword!")
        target.take_damage(damage)

    def special_move(self, target):
        damage = self.get_attack_power() * 1.5
        print(f"{self.get_name()} uses Power Slash on {target.get_name()}!")
        target.take_damage(damage)
        self.set_hp(15)
