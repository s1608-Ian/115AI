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


# 讀取學生姓名與指令筆數 N
student_name = input()
student = Student(student_name)

n = int(input())
for _ in range(n):
  cmd = input().split()
  if cmd == "add":
    student.add_score(int(cmd[1]))
  elif cmd == "avg":
    print(f"{student.calculate_average():.2f}")