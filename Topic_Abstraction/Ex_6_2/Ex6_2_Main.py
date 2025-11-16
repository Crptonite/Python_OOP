from CreditCardPayment import CreditCardPayment
from PayPalPayment import PayPalPayment

payment1 = CreditCardPayment(120.50, 1112223334445678)
payment2 = PayPalPayment(75.00, "test@gmail.com")

# Run through the same abstract interface
for payment in (payment1, payment2):
  payment.show_amount()
  payment.validate()
  payment.pay()
  print("-" * 30)