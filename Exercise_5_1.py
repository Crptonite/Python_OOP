class Vehicle:
    def __init__(self, brand, fuel_type, capacity):
        self.__brand = brand
        self.__fuel_type = fuel_type
        self.__capacity = capacity

    def get_brand(self):
        return self.__brand

    def start_engine(self):
        print(f"The {self.__brand} vehicle engine starts using {self.__fuel_type} fuel.")

    def calculate_cost(self, distance):
        cost = distance * 2
        print(f"The estimated travel cost for {self.__brand} is ${cost:.2f}.")

    def display_info(self):
        print(f"Brand: {self.__brand}, Fuel Type: {self.__fuel_type}, Capacity: {self.__capacity}")

class Truck(Vehicle):
    def __init__(self, brand, fuel_type, capacity, load_limit, maintenance_rate):
        Vehicle.__init__(self, brand, fuel_type, capacity)
        self.__load_limit = load_limit
        self.__maintenance_rate = maintenance_rate

    def start_engine(self):
        print(f"The {self.get_brand()} truck rumbles to life!")

    def calculate_cost(self, distance):
        cost = distance * self.__maintenance_rate
        print(f"Truck maintenance cost for {distance} km: ${cost:.2f}")

    def display_info(self):
        Vehicle.display_info(self)
        print(f"Load Limit: {self.__load_limit} tons, Maintenance Rate: {self.__maintenance_rate}")

class Bus(Vehicle):
    def __init__(self, brand, fuel_type, capacity, num_passengers, ticket_price):
        super().__init__(brand, fuel_type, capacity)
        self.__num_passengers = num_passengers
        self.__ticket_price = ticket_price

    def start_engine(self):
        print(f"The {self.get_brand()} bus starts!")

    def calculate_cost(self, distance):
        cost = distance * 1.5 + self.__num_passengers * self.__ticket_price
        print(f"Bus trip cost for {distance} km: ${cost:.2f}")

    def display_info(self):
        super().display_info()
        print(f"Passengers: {self.__num_passengers}, Ticket Price: ${self.__ticket_price:.2f}")

# === Main Program ===
truck = Truck("Volvo", "Diesel", 2, 20, 3.5)
bus = Bus("Mercedes", "Diesel", 50, 40, 2.5)

print("=== Fleet Information ===")
truck.display_info()
bus.display_info()

print("=== Starting Engines ===")
truck.start_engine()
bus.start_engine()

print("=== Calculating Costs ===")
truck.calculate_cost(120)
bus.calculate_cost(120)
