class Car:
    def __init__(self, brand, engine_number, color="Black"):
        self.brand = brand                   # public attribute
        self.color = color                   # public attribute (default: Black)
        self.__engine_number = engine_number # private attribute

    def show_car_info(self):
        print(f"Brand: {self.brand}, Color: {self.color}, Engine Number: {self.__engine_number}")


# Creating two Car objects
car1 = Car("Toyota", "12345")           # color uses default "Black"
car2 = Car("BMW", "67890", "Red")       # color specified as "Red"

# Displaying car information
car1.show_car_info()
car2.show_car_info()


