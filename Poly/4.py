class Payment:
    def __init__(self, amount):
        self.__amount = amount

    def pay(self):
        return f"Processing Payment of ${self.__amount}"

class CreditCardPayment(Payment):
    def __init__(self, amount, card_no):
        super().__init__(amount)
        self.__card_no = card_no

    def pay(self):
        return f"{super().pay()} using card {self.__card_no}"

# ✅ Create with parameters
credit1 = CreditCardPayment(10, "1234")
print(credit1.pay())
