from abc import abstractmethod, ABC

class BankAccount(ABC):

    def __init__(self, account_number, owner, balance: int = 0):
        self.account_number = account_number
        self.owner = owner
        self._balance = balance

    def deposit(self,amount):
        if amount <= 0:
            raise NegativeInputError("Amount cannot be negative")
        elif amount <= 0:
            raise NegativeInputError("Amount cannot be negative")
        else:
            self._balance += amount


    def withdraw(self,amount):
        if amount >= self._balance:
            raise InsufficientFundError("You cannot withdraw less than your balance")
        elif amount >= self._balance:
            raise InsufficientFundError("You cannot withdraw less than your balance")
        else:
            self._balance -= amount + 15

    @abstractmethod
    def calculate_fee(self):

        raise NotImplementedError

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.owner = new_name.strip()

    def __str__(self):
        return f"{self.account_number} {self.owner} ({self._balance}"

class SavingsAccount(BankAccount):
    def calculate_fee(self):
        return 0


class CurrentAccount(BankAccount):
    def calculate_fee(self):
        return 15

class NegativeInputError(Exception):
    pass

class InsufficientFundError(Exception):
    pass



ana = SavingsAccount(account_number="A001", owner="Ana Reyes", balance= 5000)
ben = SavingsAccount(account_number="A002", owner="Ben Cruz", balance= 1200)

ana.withdraw(1000)
ana.deposit(500)
ana.rename("Ana R. Reyes")
ben.deposit(500)
ben.withdraw(200)
ben.withdraw(1500)


print(ana)
print(ben)

#from abc import ABC, abstractmethod


#class Shape(ABC):
 #   @abstractmethod
  #  def area(self):
   #     pass