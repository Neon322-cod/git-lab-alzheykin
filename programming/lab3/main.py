import math

# Задание 1 (Вариант 26)
prod_for = 1.0
for x in range(2, 26):
    prod_for *= math.log(2 ** x, math.sqrt(x))

print("Задание 1 (for):", prod_for)