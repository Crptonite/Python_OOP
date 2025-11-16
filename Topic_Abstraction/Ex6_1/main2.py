# Ex6_1_Main.py
from WashingMachine import WashingMachine
from AirConditioner import AirConditioner

def main():
    wm = WashingMachine("Samsung", 2000, 7.5)
    wm.turn_on()
    wm.turn_off()

    ac = AirConditioner("Daikin", 1500, 22)
    ac.turn_on()
    ac.turn_off()

if __name__ == "__main__":
    main()
