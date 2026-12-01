class Point:

  def __init__(self, x, y):
    self.x = x
    self.y = y

  def distance_to(self, other_point):
    return ((self.x - other_point.x) ** 2 + (self.y - other_point.y) ** 2) ** 0.5


# 讀取點 A 與點 B 座標
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

p1 = Point(x1, y1)
p2 = Point(x2, y2)

print(f"{p1.distance_to(p2):.4f}")