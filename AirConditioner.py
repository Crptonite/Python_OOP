from Appliance import Appliance

class AirConditioner(Appliance):
    def __init__(self, brand, power_rating, temperature):
        Appliance.__init__(self, brand, power_rating, temperature)
        super().__init__(brand, power_rating)
        self.temperature = temperature

    def turn_on(self):
        print(f"Air Conditioner is cooling to {self.temperature}°C...")

    def turn_off(self):
        print("Air Conditioner is turning off.")