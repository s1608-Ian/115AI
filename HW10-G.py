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
                break  # 找到第一個匹配的就停止，避免全部移除

    def get_total(self):
        total = 0
        for item in self.items:
            total += item.price
        return total


# 讀取指令數量 N
n = int(input())
cart = ShoppingCart()

# 依序執行 N 個指令
for _ in range(n):
    command = input().split()
    action = command[0]

    if action == "add":
        name = command[1]
        price = int(command[2])
        item = Item(name, price)
        cart.add_item(item)
    elif action == "remove":
        name = command[1]
        cart.remove_item(name)
    elif action == "total":
        print(f"Total: {cart.get_total()}")
