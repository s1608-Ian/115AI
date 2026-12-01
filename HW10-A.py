class Rectangle:

  def __init__(self, width, height):
    self.width = width
    self.height = height

  def get_area(self):
    return self.width * self.height

  def get_perimeter(self):
    return 2 * (self.width + self.height)


# 讀取測試資料筆數 N
n = int(input())
for _ in range(n):
  w, h = map(int, input().split())
  rect = Rectangle(w, h)
  print(f"Area: {rect.get_area()}, Perimeter: {rect.get_perimeter()}")