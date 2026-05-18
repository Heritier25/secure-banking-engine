class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.__balance=balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance+=amount
        else:
            print("enter the positive money")


    def withdraw(self,amount):
        if amount >= 0:
            if amount <= self.__balance:
                self.__balance-=amount
            else:
                   print("enter the less or equal amount to balance")
        else:
            print("enter the positive amount")

    def access_balance(self):
        return self.__balance

    def show_balance(self):
        print("name is :",self.owner," balance : ",self.__balance)
    def transfer(self,account,amount):
       self.withdraw(amount)
       account.deposit(amount)