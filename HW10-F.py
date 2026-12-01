class Fighter:

  def __init__(self, name, hp, atk):
    self.name = name
    self.hp = hp
    self.atk = atk

  def attack(self, target):
    target.hp -= self.atk
    print(f"{self.name} attacks {target.name} for {self.atk} damage.")


# 讀取兩個戰士數值
name_a, hp_a, atk_a = input().split()
name_b, hp_b, atk_b = input().split()

a = Fighter(name_a, int(hp_a), int(atk_a))
b = Fighter(name_b, int(hp_b), int(atk_b))

# 輪流攻擊模擬
while True:
  a.attack(b)
  if b.hp <= 0:
    print(f"{a.name} wins!")
    break

  b.attack(a)
  if a.hp <= 0:
    print(f"{b.name} wins!")
    break