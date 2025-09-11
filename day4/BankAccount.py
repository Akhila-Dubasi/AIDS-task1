class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposite(self,amount):
        self.__balance+=amount
        print(amount," is deposited,current balance",self.__balance)
    def withdraw(self,amount):
        if(self.__balance>=amount):
            self.__balance-=amount
            print(amount," is withdrawn,current balance",self.__balance)
        else:
            print("Insufficient Balance")
    def get_balance(self):
        return self.__balance
class SBI(BankAccount):
    def __init__(self, balance):
        super().__init__(balance)
    def get_balance(self):
        return self.__balance()
b=BankAccount(5000)
b.deposite(500)
b.withdraw(3000)
print("Current Balance",b.get_balance())
s=SBI(300)
print(s.get_balance())
