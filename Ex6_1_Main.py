from WashingMachine import WashingMachine
from AirConditioner import AirConditioner

wm = WashingMachine("Samsung", 2000, 7.5)
ac = AirConditioner("Daikin", 1500, 22)

wm.show_info()
wm.turn_on()
wm.turn_off()

ac.show_info()
ac.turn_on()
ac.turn_off()
