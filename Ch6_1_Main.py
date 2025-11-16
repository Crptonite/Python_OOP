from Warrior import Warrior
from Mage import Mage
import random

warrior = Warrior("Thorn", 100, 20)
mage = Mage("Lyla", 80, 25)

print("=== BATTLE START ===")

# Set initial attacker/defender
attacker = warrior
defender = mage

while warrior.is_alive() and mage.is_alive():
    print(f"{attacker.get_name()}'s turn!")

    # Randomly choose between attack or special move
    move = random.choice(["attack", "special"])
    if move == "attack":
        attacker.attack(defender)
    else:
        attacker.special_move(defender)

    # Display HP after each move
    warrior.display_status()
    mage.display_status()
    print("-" * 40)

    # Switch turns
    attacker, defender = defender, attacker

# Announce result
print("=== BATTLE OVER ===")
if warrior.is_alive():
    print(f"{warrior.get_name()} emerges victorious!")
else:
    print(f"{mage.get_name()} wins the battle!")
