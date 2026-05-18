import json
from accounts import BankAccount
class bank:
    def __init__(self):
        self.accounts=[]

    def add_account(self,account):
        self.accounts.append(account)

    def show_account(self):
        for account in self.accounts:
            account.show_balance()

    def find_account(self,name):
        for account in self.accounts:
            if account.owner == name:
                 return account 
        else:
            return None
    def save_account(self):
        data=[]
        with open("bank.text","w") as file:
            for account in self.accounts:
                owner = account.owner
                balance= account.access_balance()

                account_read={
                    "owner":owner,
                    "balance":balance,
                }
                data.append(account_read)
            json.dump(data,file)
                
    def read_account(self):
        try:
            with open("bank.text","r") as file:
              data= json.load(file)


               
              for account_read in data:
                  owner= account_read["owner"]
                  balance= account_read["balance"]
            
                  new_account = BankAccount(owner,balance)
                  self.add_account(new_account)
        except FileNotFoundError:
            print("file not found")
                  