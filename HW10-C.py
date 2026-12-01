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


acc_num, init_bal = input().split()
account = Account(acc_num, int(init_bal))

n = int(input())
for _ in range(n):
  cmd = input().split()
  if cmd == "deposit":
    account.deposit(int(cmd[2]))
  elif cmd == "withdraw":
    amount = int(cmd[2])
    if account.withdraw(amount):
      print("Success")
    else:
      print("Insufficient funds")

print(f"Final Balance: {account.check_balance()}")