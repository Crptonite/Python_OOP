from Appliance import Appliance

class WashingMachine(Appliance):
    def __init__(self, brand, power_rating, capacity):
        super().__init__(brand, power_rating)
        self.capacity = capacity

    def turn_on(self):
        print(f"Washing Machine is starting with {self.capacity}kg load...")

    def turn_off(self):
        print("Washing Machine is shutting down.")
