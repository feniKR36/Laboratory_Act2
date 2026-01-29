class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner.strip()
        self.balance = balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit must be > 0")
        self.balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdraw must be > 0.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount

    def __str__(self):
        return f"{self.owner} | Balance: PHP {self.balance:.2f}"


def get_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Try again.")


def menu():
    print("""        BANK MENU
          1 Deposit
          2 Withdraw
          3 Check balance
          4 Exit
""")

def main():
    owner = input("Enter account owner name: ").strip() or "User"
    balance = get_float("Enter starting balance: ")

    acct = BankAccount(owner, balance)

    actions = {
        "1": lambda: acct.deposit(get_float("Deposit amount: ")),
        "2": lambda: acct.withdraw(get_float("Withdraw amount: ")),
        "3": lambda: print(acct),
    }

    while True:
        menu()
        choice = input("Choose an option: ").strip()

        if choice == "4":
            print("Bye")
            break

        try:
            actions[choice]()
            if choice in {"1", "2"}:
                print("Account updated.", "Name:", acct)
        except KeyError:
            print("Invalid menu option.")
        except ValueError as e:
            print(f"Try again.{e}")


if __name__ == "__main__":
    main()
