from Character import Character

class Mage(Character):
    def attack(self, target):
        damage = self.get_attack_power() * 0.8
        print(f"{self.get_name()} casts a magic bolt at {target.get_name()}!")
        target.take_damage(damage)

    def special_move(self, target):
        damage = self.get_attack_power() * 2.0
        print(f"{self.get_name()} casts Fireball at {target.get_name()}!")
        target.take_damage(damage)
        self.set_hp(10)
