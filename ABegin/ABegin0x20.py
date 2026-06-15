from math import sqrt

x1, y1 = float(input()), float(input())
x2, y2 = float(input()), float(input())

print(f"{sqrt(pow(x2 - x1, 2) + pow(y2 - y1, 2)):.2f}")