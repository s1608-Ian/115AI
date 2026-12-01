class Item:

  def __init__(self, name, price):
    self.name = name
    self.price = price


class ShoppingCart:

  def __init__(self):
    self.items = []

  def add_item(self, item):
    self.items.append(item)

  def remove_item(self, item_name):
    for item in self.items:
      if item.name == item_name:
        self.items.remove(item)
        break

  def get_total(self):
    return sum(item.price for item in self.items)


# 主程式
cart = ShoppingCart()
n = int(input())

for _ in range(n):
  cmd = input().split()  # 例如：['add', 'Apple', '30'] 或 ['total']

  if cmd[0] == "add":
    name = cmd[1]
    price = int(cmd[2])
    cart.add_item(Item(name, price))

  elif cmd[0] == "remove":
    item_name = cmd[1]
    cart.remove_item(item_name)

  elif cmd[0] == "total":
    print(f"Total: {cart.get_total()}")