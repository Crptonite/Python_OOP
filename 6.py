class Food:
    def __init__(self, name, secret_recipe, category="Snack"):
        self.name = name                      # public attribute
        self.category = category              # public attribute (default: Snack)
        self.__secret_recipe = secret_recipe  # private attribute

    def show_food_info(self):
        print(f"Name: {self.name}, Category: {self.category}, Secret Recipe: {self.__secret_recipe}")

    # method to update the private attribute
    def update_secret_recipe(self, new_recipe):
        self.__secret_recipe = new_recipe


# Creating two Food objects
food1 = Food("Pizza", "Cheese Blend", "Main Dish")
food2 = Food("Ice Cream", "Vanilla Extract")   # category uses default "Snack"

# Displaying their information
food1.show_food_info()
food2.show_food_info()

# Updating Pizza's secret recipe
food1.update_secret_recipe("Tomato Sauce")

# Displaying Pizza info again after update
food1.show_food_info()
