
class BankAccount:
    def _init_(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.__balance = balance  
        self.transactions = []     

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append(f"Deposited: {amount}")
            print(f" {amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    # Withdraw money
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.transactions.append(f"Withdrawn: {amount}")
            print(f"{amount} withdrawn successfully.")
        else:
            print(" Insufficient balance or invalid amount.")

    # Check balance
    def check_balance(self):
        print(f" Current Balance: {self.__balance}")
        return self.__balance

    # Show transaction history
    def show_transactions(self):
        print(f"\n Transaction History for {self.account_holder}:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print(" -", t)


# Child class: SavingsAccount (Inheritance)
class SavingsAccount(BankAccount):
    def _init_(self, account_holder, balance=0, interest_rate=0.05):
        super()._init_(account_holder, balance)  # call parent constructor
        self.interest_rate = interest_rate

    # Add yearly interest
    def add_interest(self):
        interest = self.check_balance() * self.interest_rate
        self.deposit(interest)
        print(f" Interest of {interest} added.")


# Child class: CurrentAccount (Inheritance)
class CurrentAccount(BankAccount):
    def _init_(self, account_holder, balance=0, overdraft_limit=500):
        super()._init_(account_holder, balance)
        self.overdraft_limit = overdraft_limit

    # Override withdraw method
    def withdraw(self, amount):
        if amount > 0 and amount <= self.check_balance() + self.overdraft_limit:
            # Access parent withdraw logic
            super().withdraw(amount)
        else:
            print("❌ Exceeded overdraft limit.")


if _name_ == "_main_":
    # Create Savings Account
    acc1 = SavingsAccount("Bhanu", 1000)
    acc1.deposit(500)
    acc1.withdraw(300)
    acc1.add_interest()
    acc1.check_balance()
    acc1.show_transactions()

    print("\n" + "-"*40 + "\n")

    # Create Current Account
    acc2 = CurrentAccount("Prakash", 200)
    acc2.deposit(100)
    acc2.withdraw(400)   # Allowed with overdraft
    acc2.check_balance()
    acc2.show_transactions()