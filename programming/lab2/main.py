import math

a = 0.1
b = 3.0
h = float(input("Введите шаг табулирования h (например, 0.2): "))

# --- Вариант 1: Использование цикла for ---
print("\nТаблица значений (цикл for):")
print("-" * 25)
print(f"{'x':^10} | {'y(x)':^12}")
print("-" * 25)

steps = int(round((b - a) / h))
for i in range(steps + 1):
    x = a + i * h
    if x <= b + 1e-9:
        y = math.sqrt(1 + x) - 3 * math.cos(x)
        print(f"{x:10.4f} | {y:12.4f}")

# --- Вариант 2: Использование цикла while ---
print("\nТаблица значений (цикл while):")
print("-" * 25)
print(f"{'x':^10} | {'y(x)':^12}")
print("-" * 25)

x = a
while x <= b + 1e-9:
    y = math.sqrt(1 + x) - 3 * math.cos(x)
    print(f"{x:10.4f} | {y:12.4f}")
    x += h