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
    return False

  def check_balance(self):
    return self.balance


# 第一行輸入帳號與初始餘額
acc_num, init_bal = input().split()
account = Account(acc_num, int(init_bal))

# 第二行讀取指令筆數 N
n = int(input())
for _ in range(n):
  cmd = input().split()
  if cmd == "deposit":
    account.deposit(int(cmd[1]))
  elif cmd == "withdraw":
    amount = int(cmd[1])
    if account.withdraw(amount):
      print("Success")
    else:
      print("Insufficient funds")

print(f"Final Balance: {account.check_balance()}")