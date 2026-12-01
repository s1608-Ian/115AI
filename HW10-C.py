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


# 1. 讀取帳號與初始餘額
acc_num, init_bal = input().split()
account = Account(acc_num, int(init_bal))

# 2. 讀取指令數量 N
n = int(input())

# 3. 處理 N 筆指令
for _ in range(n):
  cmd = input().split()  # cmd 會是 ['deposit', '100'] 或 ['withdraw', '1500']

  # ⚠️ 關鍵修正：必須用 cmd 比對指令字串！
  if cmd == "deposit":
    account.deposit(int(cmd[2]))  # 使用 cmd[2] 取得金額

  elif cmd == "withdraw":
    if account.withdraw(int(cmd[2])):
      print("Success")
    else:
      print("Insufficient funds")

# 4. 輸出最終餘額
print(f"Final Balance: {account.check_balance()}")