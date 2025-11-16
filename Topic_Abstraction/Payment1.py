# Example 2: Importing User-Defined Module
class Payment:
  def __init__(self, amount, method):
    self.amount = amount
    self.method = method
  def make_payment(self):
    print(f"Processing payment of ${self.amount} using {self.method}.")
  def payment_status(self):
    print("Payment successful!")