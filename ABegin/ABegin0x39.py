from math import sqrt

A, B, C = float(input()), float(input()), float(input())

D = B**2 - 4*A*C
x1 = (-B - sqrt(D)) / (2*A)
x2 = (-B + sqrt(D)) / (2*A)

print(f"Меньший корень: {min(x1, x2):.2f}")
print(f"Больший корень: {max(x1, x2):.2f}")