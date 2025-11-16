# Parent Class
class Vehicle:
    def __init__(self, brand, fuel_type, capacity):
        self.__brand = brand
        self.__fuel_type = fuel_type
        self.__capacity = capacity

    def get_brand(self):
        return self.__brand

    def start_engine(self):
        print(f"{self.__brand} engine started. Fuel type: {self.__fuel_type}")

    def calculate_cost(self, distance):
        cost = distance * 2
        print(f"Cost for {distance} km: ${cost:.2f}")
        return cost

    def display_info(self):
        print("Vehicle Information:")
        print(f"Brand: {self.__brand}")
        print(f"Fuel Type: {self.__fuel_type}")
        print(f"Capacity: {self.__capacity}")


# Child Class - Truck
class Truck(Vehicle):
    def __init__(self, brand, fuel_type, capacity, load_limit, maintenance_rate):
        super().__init__(brand, fuel_type, capacity)
        self.__load_limit = load_limit
        self.__maintenance_rate = maintenance_rate

    def start_engine(self):
        print(f"Truck {self.get_brand()} engine roars to life!")

    def calculate_cost(self, distance):
        cost = distance * self.__maintenance_rate
        print(f"Truck maintenance cost for {distance} km: ${cost:.2f}")
        return cost

    def display_info(self):
        super().display_info()
        print(f"Load Limit: {self.__load_limit} tons")
        print(f"Maintenance Rate: {self.__maintenance_rate}")


# Child Class - Bus
class Bus(Vehicle):
    def __init__(self, brand, fuel_type, capacity, num_passengers, ticket_price):
        super().__init__(brand, fuel_type, capacity)
        self.__num_passengers = num_passengers
        self.__ticket_price = ticket_price

    def start_engine(self):
        print(f"Bus {self.get_brand()} engine is now running smoothly.")

    def calculate_cost(self, distance):
        cost = distance * 1.5 + self.__num_passengers * 2
        print(f"Bus travel cost for {distance} km: ${cost:.2f}")
        return cost

    def display_info(self):
        super().display_info()
        print(f"Number of Passengers: {self.__num_passengers}")
        print(f"Ticket Price: ${self.__ticket_price}")


# === Example usage ===
truck = Truck("Volvo", "Diesel", 2, 20, 3.5)
bus = Bus("Mercedes", "Diesel", 50, 40, 2.5)

print("=== TRUCK DETAILS ===")
truck.display_info()
truck.start_engine()
truck.calculate_cost(100)

print("\n=== BUS DETAILS ===")
bus.display_info()
bus.start_engine()
bus.calculate_cost(100)
    
    
    
    
    
    
    
    

truck = Truck()