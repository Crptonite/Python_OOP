from Payment import Payment

class PayPalPayment(Payment):
    def __init__(self, amount, email):
        super().__init__(amount)
        self.email = email

    def validate(self):
        if "@" in self.email:
            print("PayPal account validated successfully.")
        else:
            print("Invalid PayPal email address.")

    def pay(self):
        print("Processing PayPal payment...")
        print("Payment successful via PayPal!")
