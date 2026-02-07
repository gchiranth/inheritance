class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited. New balance: {self.balance}")
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn. New balance: {self.balance}")
        else:
            print("Insufficient balance!")
    def display_balance(self):
        print(f"Account Holder: {self.account_holder}, Balance: {self.balance}")
class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance=0, interest_rate=0.05):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest of {interest} added. New balance: {self.balance}")
class CurrentAccount(BankAccount):
    def __init__(self, account_holder, balance=0, overdraft_limit=500):
        super().__init__(account_holder, balance)
        self.overdraft_limit = overdraft_limit
    def withdraw_with_overdraft(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"{amount} withdrawn with overdraft. New balance: {self.balance}")
        else:
            print("Overdraft limit exceeded!")
print("=== Savings Account Test ===")
savings = SavingsAccount("Alice", 1000, 0.1)
savings.display_balance()
savings.deposit(500)
savings.withdraw(200)
savings.add_interest()
savings.display_balance()

print("\n=== Current Account Test ===")
current = CurrentAccount("Bob", 500, 1000)
current.display_balance()
current.deposit(300)
current.withdraw(600)
current.withdraw_with_overdraft(1200)
current.display_balance()
