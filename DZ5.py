start = int(input("Введи початок діапазону: "))
end = int(input("Введи кінець діапазону: "))

print("\n--- Завдання 1 ---")
for i in range(start, end + 1):
    if i % 7 == 0:
        print(i)

print("\n--- Завдання 2 ---")
print("Усі числа:")
for i in range(start, end + 1):
    print(i, end=" ")

print("\nУ спадному порядку:")
for i in range(end, start - 1, -1):
    print(i, end=" ")

print("\nКратні 7:")
for i in range(start, end + 1):
    if i % 7 == 0:
        print(i, end=" ")

count5 = 0
for i in range(start, end + 1):
    if i % 5 == 0:
        count5 += 1
print("\nКількість чисел, кратних 5:", count5)

print("\n--- Завдання 3 (FizzBuzz) ---")
for i in range(start, end + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("Fizz Buzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

print("\n--- Завдання 4 ---")
step = int(input("Введи крок: "))
order = input("Виводити прямо чи назад? (p/n): ")

if order == "p":
    i = start
    while i <= end:
        print(i)
        i += step
else:
    i = end
    while i >= start:
        print(i)
        i -= step

print("\n--- Завдання 5 ---")
if start > end:
    start, end = end, start

product = 1
found = False

for i in range(start, end + 1):
    if i % 4 == 0 and i % 6 != 0:
        product *= i
        found = True

if found:
    print("Добуток:", product)
else:
    print("Таких чисел немає")

print("\n--- Завдання 6 ---")
A = int(input("Введи число A: "))
N = int(input("Введи ступінь N: "))

result = 1
for i in range(N):
    result *= A

print("Результат:", result)
