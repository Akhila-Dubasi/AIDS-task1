class Payment:
    def payment(self,amount):
        pass
class Cashpayment(Payment):
    def pay(self,amount):
        print("Paid ₹",amount," in cash")
class Cardpayment(Payment):
    def pay(self,amount):
        print("Paid ₹",amount," in card")
class UPIpayment(Payment):
    def pay(self,amount):
        print("Paid ₹",amount," using UPI")
payments=[Cashpayment(),Cardpayment(),UPIpayment()]
for p in payments:
    p.pay(1000)
