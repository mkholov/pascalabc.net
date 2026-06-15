from math import sqrt

x1, y1 = float(input()), float(input())
x2, y2 = float(input()), float(input())
x3, y3 = float(input()), float(input())

a = sqrt(pow(x3 - x2, 2) + pow(y3 - y2, 2))
b = sqrt(pow(x3 - x1, 2) + pow(y3 - y1, 2))
c = sqrt(pow(x2 - x1, 2) + pow(y2 - y1, 2))

p = (a + b + c) / 2
P = p * 2
S = sqrt(p * (p - a) * (p - b) * (p - c))


print(f"Периметр: {P:.2f}")
print(f"Площадь: {S:.2f}")