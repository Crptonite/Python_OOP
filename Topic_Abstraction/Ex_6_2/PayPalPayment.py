from Payment import Payment

class PayPalPayment(Payment):
  def __init__(self, amount, email):
    super().__init__(amount)
    self.email = email
  def validate(self):
    if "@" not in self.email:
        print("Invalid email address.")
    else:
        print("Email is valid.")
  def pay(self):
    print(f"You are paying {self.amount}")