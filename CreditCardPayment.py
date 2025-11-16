from Payment import Payment

class CreditCardPayment(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.card_number = card_number

    def validate(self):
        if len(str(self.card_number)) == 16:
            print("Credit card validated successfully.")
        else:
            print("Invalid credit card number.")

    def pay(self):
        print("Processing credit card payment...")
        print("Payment successful via Credit Card!")
