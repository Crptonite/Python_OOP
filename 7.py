class Phone:
    def __init__(self, screen_size, storage, battery_level):
        self.screen_size = screen_size
        self.storage = storage
        self.__battery_level = battery_level

    def update_battery_level(self, battery_level):
        self.__battery_level = battery_level

    def show_phone_info(self):
        print(f"Screen Size: {self.screen_size}, Storage: {self.storage}, Battery Level: {self.__battery_level}")


# test program
phone_1 = Phone(6.5, 128, 100)
phone_1.show_phone_info()

phone_1.update_battery_level(85)
phone_1.show_phone_info()


# Dict