class Student:

  def __init__(self, name):
    self.name = name
    self.scores = []

  def add_score(self, score):
    self.scores.append(score)

  def calculate_average(self):
    if not self.scores:
      return 0.0
    return sum(self.scores) / len(self.scores)


# 1. 讀取學生姓名
student_name = input()
student = Student(student_name)

# 2. 讀取操作筆數 N
n = int(input())

# 3. 逐筆處理 N 個指令
for _ in range(n):
  cmd = input().split()  # cmd 會是 ['add', '85'] 或 ['avg']
  if cmd[0] == "add":  # 取第一個元素 cmd[0] 比對指令
    student.add_score(int(cmd[1]))  # 取第二個元素 cmd[1] 轉整數
  elif cmd[0] == "avg":
    print(f"{student.calculate_average():.2f}")