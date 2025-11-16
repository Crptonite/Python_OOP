class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start_engine(self):
        print(f"The {self.brand} vehicle engine starts with a rumble.")

    def stop_engine(self):
        print(f"The {self.brand} vehicle engine stops.")

class Car(Vehicle):
    def __init__(self, brand, passengers):
        Vehicle.__init__(self, brand)  # Calling base class constructor directly
        self.passengers = passengers

    def start_engine(self):
        print(f"The {self.brand} car starts smoothly and can carry {self.passengers} passengers.")

    def stop_engine(self):
        print(f"The {self.brand} car engine shuts down quietly after dropping off passengers.")

class Motorcycle(Vehicle):
    def __init__(self, brand, petrol_type):
        Vehicle.__init__(self, brand)
        self.petrol_type = petrol_type

    def start_engine(self):
        print(f"The {self.brand} motorcycle engine roars to life using {self.petrol_type} petrol.")

    def stop_engine(self):
        print(f"The {self.brand} motorcycle engine stops with a soft rumble.")

class ElectricCar(Vehicle):
    def __init__(self, brand, max_distance):
        Vehicle.__init__(self, brand)
        self.max_distance = max_distance

    def start_engine(self):
        print(f"The {self.brand} electric car powers up silently with a max range of {self.max_distance} km.")

    def stop_engine(self):
        print(f"The {self.brand} electric car powers down silently after a long drive.")

car = Car("Toyota", 5)
motorcycle = Motorcycle("Yamaha", "unleaded")
electric_car = ElectricCar("Tesla", 450)

print("=== Vehicle Demonstration ===")
car.start_engine()
car.stop_engine()

motorcycle.start_engine()
motorcycle.stop_engine()

electric_car.start_engine()
electric_car.stop_engine()
