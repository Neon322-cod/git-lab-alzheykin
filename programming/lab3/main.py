import math

# Задание 1 (Вариант 26)
prod_for = 1.0
for x in range(2, 26):
    prod_for *= math.log(2 ** x, math.sqrt(x))

print("Задание 1 (for):", prod_for)

prod_while = 1.0
x = 2
while x <= 25:
    prod_while *= math.log(2 ** x, math.sqrt(x))
    x += 1

print("Задание 1 (while):", prod_while)