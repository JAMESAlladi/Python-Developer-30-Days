# Day 22 - Python Encapsulation

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ${amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: ${amount}")
        else:
            print("Insufficient funds or invalid amount.")

    def display_balance(self):
        print(f"Account owner: {self.owner}")
        print(f"Balance: ${self.__balance}")


account = BankAccount("James", 1000)
account.display_balance()
account.deposit(250)
account.withdraw(100)
account.display_balance()
