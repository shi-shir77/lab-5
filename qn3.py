# 3. Create a class BankAccount with attributes account_holder,
# account_number, and balance.
# ● Add methods deposit(amount) and withdraw(amount) that update the
# balance.
# ● Add a method show_balance() that prints the current balance.
# ● Create an object and perform a deposit, a withdrawal, and show the
# balance.

class BankAccount:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder=account_holder
        self.account_number=account_number
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        self.balance-=amount
    def showBalance(self):
        print(self.account_holder,self.account_number,self.balance)

c1=BankAccount("Shishir Poudel",9844,0)
c1.showBalance()
c1.deposit(10000)
c1.showBalance()
c1.withdraw(9000)
c1.showBalance()



