# Base Class
class Payment:
    def pay(self, amount):
        print("Processing payment of", amount)


# Subclass - Credit Card Payment
class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card.")
        print("Credit Card transaction successful.\n")


# Subclass - UPI Payment
class UPIPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI.")
        print("UPI transaction successful.\n")


# Subclass - Wallet Payment
class WalletPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Digital Wallet.")
        print("Wallet transaction successful.\n")


# Polymorphism Demonstration
def process_payment(payment_method, amount):
    payment_method.pay(amount)


# Creating Objects
credit = CreditCardPayment()
upi = UPIPayment()
wallet = WalletPayment()

# Processing Payments
process_payment(credit, 2000)
process_payment(upi, 1500)
process_payment(wallet, 500)