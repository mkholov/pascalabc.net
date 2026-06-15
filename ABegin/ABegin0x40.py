A1, B1, C1 = float(input()), float(input()), float(input())
A2, B2, C2 = float(input()), float(input()), float(input())

D = A1 * B2 - A2 * B1
x = (C1 * B2 - C2 * B1) / D
y = (A1 * C2 - A2 * C1) / D

print(f"x = {x:.2f}")
print(f"y = {y:.2f}")