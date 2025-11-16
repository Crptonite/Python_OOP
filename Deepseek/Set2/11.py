class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total(self):
        return self.price * self.quantity

    def to_dict(self):
      return 

class ShoppingCart:
    def __init__(self):
        self.items = {}  # name → Item object

    def add_item(self, name, price, qty):
        if name in self.items:
            self.items[name].quantity += qty
        else:
            self.items[name] = Item(name, price, qty)

    def remove_item(self, name):
        if name in self.items:
            del self.items[name]

    def get_total(self):
        return sum(item.get_total() for item in self.items.values())

    def most_expensive_item(self):
        if not self.items:
            return None
        return max(self.items.values(), key=lambda i: i.price).name


# -------------------- TEST --------------------
if __name__ == "__main__":
    cart = ShoppingCart()

    cart.add_item("Apple", 2, 5)
    cart.add_item("Laptop", 1200, 1)
    cart.add_item("Pen", 1.5, 10)

    print("Total:", cart.get_total())  # 1200 + 10 + 15 = 1225
    print("Most expensive:", cart.most_expensive_item())
    cart.remove_item("Pen")
    print("Total after removing pen:", cart.get_total())
