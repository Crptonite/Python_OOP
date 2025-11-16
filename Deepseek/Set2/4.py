class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self._speed = 0  # Protected attribute
    
    def start(self):
        return f"{self.make} {self.model} starting..."
    
    def stop(self):
        self._speed = 0
        return f"{self.make} {self.model} stopping..."
    
    def accelerate(self, increment):
        self._speed += increment
        return f"Speed: {self._speed} mph"

class Car(Vehicle):
    def __init__(self, make, model, year, num_doors):
        super().__init__(make, model, year)
        self.num_doors = num_doors
    
    def open_trunk(self):
        return "Trunk opened"

class Motorcycle(Vehicle):
    def __init__(self, make, model, year, engine_size):
        super().__init__(make, model, year)
        self.engine_size = engine_size
    
    def wheelie(self):
        return "Doing a wheelie!"

class Truck(Vehicle):
    def __init__(self, make, model, year, payload_capacity):
        super().__init__(make, model, year)
        self.payload_capacity = payload_capacity
    
    def load_cargo(self, weight):
        if weight <= self.payload_capacity:
            return f"Loaded {weight} kg of cargo"
        return "Over capacity!"

# Test
car = Car("Toyota", "Camry", 2023, 4)
bike = Motorcycle("Harley", "Davidson", 2022, "1200cc")
truck = Truck("Ford", "F-150", 2023, 2000)

print(car.start())
print(bike.wheelie())
print(truck.load_cargo(1500))