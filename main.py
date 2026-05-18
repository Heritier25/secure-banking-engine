from accounts import BankAccount
from banke import bank
account1=BankAccount("muhire",200)


acount2= BankAccount("holy",300)

bank1=bank()

bank1.add_account(account1)
bank1.add_account(acount2)

found= bank1.find_account("holy")
found.show_balance()
found.deposit(200)
found.show_balance()
bank1.save_account()
acount2.transfer(account1,200)
account1.transfer(acount2,100)
bank1.save_account()
account1.show_balance()
acount2.show_balance()
bank1.save_account()
bank1.read_account()
