from datetime import datetime
import re


class InvalidUsernameError(Exception):
    pass


class WeakPasswordError(Exception):
    pass


class InvalidAgeError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


class User:
    def __init__(self, username, password, age, balance):
        self.username = username
        self.password = password
        self.age = age
        self.account = BankAccount(balance)


class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise InsufficientBalanceError("Requested amount exceeds current balance.")

        self.balance -= amount

    def get_balance(self):
        return self.balance


class Validator:
    @staticmethod
    def validate_username(username, users):
        if len(username) < 6:
            raise InvalidUsernameError("Username must contain at least 6 characters.")

        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", username):
            raise InvalidUsernameError(
                "Username can only contain English letters, numbers and underscore, "
                "and cannot start with a number."
            )

        if username in users:
            raise InvalidUsernameError("Username already exists.")

    @staticmethod
    def validate_password(password):
        if len(password) < 8:
            raise WeakPasswordError("Password must contain at least 8 characters.")

        if not re.search(r"[A-Z]", password):
            raise WeakPasswordError(
                "Password must contain at least one uppercase letter."
            )

        if not re.search(r"[a-z]", password):
            raise WeakPasswordError(
                "Password must contain at least one lowercase letter."
            )

        if not re.search(r"\d", password):
            raise WeakPasswordError("Password must contain at least one number.")

        if not re.search(r"[@#$%&*!]", password):
            raise WeakPasswordError(
                "Password must contain at least one special character (@#$%&*!)."
            )

    @staticmethod
    def validate_age(age):
        if not isinstance(age, int) or age < 18 or age > 80:
            raise InvalidAgeError("Age must be an integer between 18 and 80.")

    @staticmethod
    def validate_balance(balance):
        if balance < 100000:
            raise ValueError("Initial balance must be at least 100000 toman.")


class BankSystem:
    def __init__(self):
        self.users = {}

    def log_error(self, error):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("log.txt", "a", encoding="utf-8") as file:
            file.write(f"{timestamp} | {type(error).__name__} | {error}\n")

    def register_user(self):
        while True:
            try:
                username = input("Username: ")
                password = input("Password: ")
                age = int(input("Age: "))
                balance = float(input("Balance: "))

                Validator.validate_username(username, self.users)
                Validator.validate_password(password)
                Validator.validate_age(age)
                Validator.validate_balance(balance)

                user = User(username, password, age, balance)
                self.users[username] = user

                print("\nRegistration Successful\n")
                return user

            except ValueError as error:
                print(f"ValueError: {error}")
                self.log_error(error)

            except InvalidUsernameError as error:
                print(f"InvalidUsernameError: {error}")
                self.log_error(error)

            except WeakPasswordError as error:
                print(f"WeakPasswordError: {error}")
                self.log_error(error)

            except InvalidAgeError as error:
                print(f"InvalidAgeError: {error}")
                self.log_error(error)

            finally:
                print("Operation logged.\n")

    def show_menu(self, user):
        while True:
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Show Balance")
            print("4. Exit")

            try:
                choice = int(input("\nChoice: "))

                if choice == 1:
                    amount = float(input("Amount: "))
                    user.account.deposit(amount)
                    print("Deposit successful.")

                elif choice == 2:
                    amount = float(input("Amount: "))
                    user.account.withdraw(amount)
                    print("Withdrawal successful.")

                elif choice == 3:
                    print(
                        f"Current balance: " f"{user.account.get_balance():,.0f} toman"
                    )

                elif choice == 4:
                    print("Goodbye!")
                    break

                else:
                    raise ValueError("Invalid menu choice.")

            except ValueError as error:
                print(f"ValueError: {error}")
                self.log_error(error)

            except InsufficientBalanceError as error:
                print(f"InsufficientBalanceError: {error}")
                self.log_error(error)

            finally:
                print("Operation logged.\n")

    def run(self):
        user = self.register_user()
        self.show_menu(user)


def main():
    bank = BankSystem()
    bank.run()


if __name__ == "__main__":
    main()
