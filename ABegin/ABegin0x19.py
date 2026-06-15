x1, y1 = float(input()), float(input())
x2, y2 = float(input()), float(input())

a = abs(x2 - x1)
b = abs(y2- y1)
P = 2 * (a + b)
S = a * b

print(f"Периметр: {P:.2f}")
print(f"Площадь: {S:.2f}")