
# class account:
#     def __init__(self,name , acno,n,i):
#         self.name=name
#         self.acno=acno
#         self.balance=1000
#         print("account created")
#     def deposit(self):
#         self.balance +=10
#     def withdaw(self):
#         self.balance-=10
#         # if self.speed<0:
#         #     self.speed=0
# # n=int(input("enter the name :"))
# # i=int(input("enter the account number "))
# account1=account(12456,"arun")
# account1.deposit(500)
# account1.deposit(1000)
# print(account1.balance)







class Account:
    def __init__(self, name, acno):
        self.name = name
        self.acno = acno
        self.balance = 1000
        print("Account created")
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive")
    def withdraw(self, amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                print(f"Withdrew {amount}. New balance: {self.balance}")
            else:
                print("Insufficient balance")
        else:
            print("Withdrawal amount must be positive")
account1 = Account("arun", 12456)
account1.deposit(500)
account1.deposit(1001)
account1.withdraw(100066)
print(f"Final balance: {account1.balance}")
