X, A, Y, B = float(input()), float(input()), float(input()), float(input())

AX = A / X
BY = B / Y 

print(f"Стоимость 1 кг шоколадных конфет: {AX:.2f}")
print(f"Стоимость 1 кг ирисок: {BY:.2f}")
print(f"Во сколько раз шоколадные конфеты дороже ирисок: {(AX / BY):.2f}")
