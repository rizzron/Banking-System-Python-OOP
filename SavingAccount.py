from BankAccount import *


class SavingAccount(BankAccount):
    def __init__(self, balance, account_name, account_type = "Saving Account"):
        super().__init__(balance, account_name)
        self.account_type = account_type
        print(f"Account '{self.account_name}' has been created with initial amount {self.balance}$.")

    def get_balance(self):
        self.balance =  self.balance * 1.05
        print(f"Balance for the account '{self.account_name}' is {self.balance}")

    def get_account_type(self):
        print(f"Account type for '{self.account_name}' is {self.account_type}")

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"{amount}$ added to the account {self.account_name}, new balance is {self.balance}")

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise "Withdraw amount must a positive."
            if amount > self.balance:
                raise "Insufficient balance!!"

            self.balance = self.balance - amount
            print(f"The withdraw is done, new balance for {self.account_name} is {self.balance}")
        except ValueError as e:
            print(f"Withdraw can't be proceed: {e}.")

    def transfer(self, amount, account):
        try:
            if amount <= 0:
                raise "Withdraw amount must a positive."
            if amount > self.balance:
                raise "Insufficient balance!!"

            self.balance = self.balance - amount
            account.deposit(amount)
            print(f"Transfer completed to the account {account.account_name}.")
        except ValueError as e:
            print(f""
                  f"Withdraw can't be proceed: {e}.")

