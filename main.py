from SavingAccount import *
from CurrentAccount import *

rizz_info = {'balance': 2000, 'account_name': "Rizvy Kamal"}
fizz_info = {'balance': 1000, 'account_name': "Mustafizur"}

rizz = CurrentAccount(**rizz_info)
fizz = SavingAccount(**fizz_info)

print("\n")

rizz.get_balance()
rizz.get_account_type()
rizz.deposite(1000)
rizz.withdraw(100)
rizz.transfer(20, fizz)

print("\n")


fizz.get_balance()
fizz.get_account_type()
fizz.deposite(500)
fizz.transfer(2000, rizz)
