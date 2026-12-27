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

# Задание 2 (Вариант 26): двойная сумма при n от 1 до 10 и m от 1 до 10
sum_for_for = 0.0
for n in range(1, 11):
    for m in range(1, 11):
        sum_for_for += (1 / (m ** 2 + n) + 1 / (m + n)) ** 2.5

sum_while_while = 0.0
n = 1
while n <= 10:
    m = 1
    while m <= 10:
        sum_while_while += (1 / (m ** 2 + n) + 1 / (m + n)) ** 2.5
        m += 1
    n += 1

print("\nЗадание 2 (for-for):", sum_for_for)
print("Задание 2 (while-while):", sum_while_while)

sum_while_for = 0.0
n = 1
while n <= 10:
    for m in range(1, 11):
        sum_while_for += (1 / (m ** 2 + n) + 1 / (m + n)) ** 2.5
    n += 1

print("Задание 2 (while-for):", sum_while_for)