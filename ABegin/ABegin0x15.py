from math import sqrt

S = float(input())
PI = 3.14

R = sqrt(S / PI)
D = 2 * sqrt(S / PI)
L = 2 * PI * R

print(f"D = {D:.2f}")
print(f"L = {L:.2f}")