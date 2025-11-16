# Ch6_1_Main.py
import random
from Warrior import Warrior
from Mage import Mage

def main():
    warrior = Warrior("Thorn", 100, 20)
    mage = Mage("Lyla", 80, 25)

    attacker = warrior
    defender = mage

    print("=== Battle Start! ===")

    # Battle loop
    while warrior.is_alive() and mage.is_alive():
        # Randomly choose attack or special move
        action = random.choice(["attack", "special_move"])
        
        print(f"\n{attacker.get_name()}'s turn!")
        if action == "attack":
            attacker.attack(defender)
        else:
            attacker.special_move(defender)

        # Show HP after attack
        attacker.display_status()
        defender.display_status()

        # Check if battle should end
        if not defender.is_alive():
            print(f"\n{defender.get_name()} has been defeated!")
            print(f"{attacker.get_name()} is victorious!")
            break

        # Switch turns
        attacker, defender = defender, attacker

    print("\n=== Battle Over ===")

if __name__ == "__main__":
    main()
