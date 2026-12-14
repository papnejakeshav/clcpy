def add():
  a = int(input( "enter a number :"))
  b = int(input("enter a number :"))
  print(a + b)
def sub():
  a = int(input( "enter a number :"))
  b = int(input("enter a number :"))
  print(a - b)
def multy():
  a = int(input( "enter a number :"))
  b = int(input("enter a number :"))
  print(a * b)
def divide():
  a = int(input( "enter a number :"))
  b = int(input("enter a number :"))
  print(a / b)

c = input(" what do you want to do? + - * / ")
if c == "+":
  add()
elif c == "-":
  sub()
elif c == "*":
  multy()
elif c == "/":
  divide()
else:
  print(" wrong input , plese choose given + - * / only ")
