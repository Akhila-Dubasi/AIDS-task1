x=int(input())
y=int(input())
try:
    c=x/y
except ZeroDivisionError:
    print("Error: Division by zero is not allowed")
else:
    print(c)
finally:
    print(x,y)