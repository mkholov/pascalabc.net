from math import sqrt

a, b = float(input()), float(input())

c = sqrt(pow(a, 2) + pow(b, 2))
P = a + b + c

print(f"c = {c:.2f}")
print(f"P = {P:.2f}")