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


cart = ShoppingCart()
n = int(input())

for _ in range(n):
  cmd = input().split()
  if cmd == "add":
    name = cmd[2]
    price = int(cmd[5])
    cart.add_item(Item(name, price))
  elif cmd == "remove":
    item_name = cmd[2]
    cart.remove_item(item_name)
  elif cmd == "total":
    print(f"Total: {cart.get_total()}")