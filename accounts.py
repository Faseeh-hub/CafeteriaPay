import threading
import random

class StudentAccount:
    def __init__(self, student_id, balance):
        self.student_id = student_id
        self.balance = balance
        self.lock = threading.Lock()

    def deduct(self, amount):
        with self.lock:  # CRITICAL SECTION
            if self.balance >= amount:
                self.balance -= amount
                return True
            else:
                return False


class AccountManager:
    def __init__(self):
        self.accounts = {}
        self.create_accounts()

    def create_accounts(self):
        for i in range(1, 21):  # 20 students
            balance = random.randint(500, 1500)
            self.accounts[i] = StudentAccount(i, balance)

    def get_account(self, student_id):
        return self.accounts.get(student_id)

    def print_all_accounts(self):
        print("\n--- Student Accounts ---")
        for acc in self.accounts.values():
            print(f"Student {acc.student_id} | Balance: {acc.balance}")


if __name__ == "__main__":
    manager = AccountManager()
    manager.print_all_accounts()
