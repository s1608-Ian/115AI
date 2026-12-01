class Account:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        else:
            return False

    def check_balance(self):
        return self.balance


# 讀取第一行：帳號與初始餘額
acc_num, init_balance = input().split()
account = Account(acc_num, int(init_balance))

# 讀取第二行：指令數量 N
n = int(input())

# 依序執行 N 行指令
for _ in range(n):
    command = input().split()
    action = command[0]
    amount = int(command[1])

    if action == "deposit":
        account.deposit(amount)
    elif action == "withdraw":
        if account.withdraw(amount):
            print("Success")
        else:
            print("Insufficient funds")

# 輸出最終餘額
print(f"Final Balance: {account.check_balance()}")
