# Вариант 21. Задание 2.
# Дан целочисленный список размера N.
# Если список содержит все числа от 1 до N, вывести 0.
# Иначе вывести номер первого недопустимого элемента.

n = int(input('Введите размер списка: '))
a = []

for i in range(n):
    a.append(int(input('Введите элемент: ')))

print('Исходный список:', a)

b = []
result = 0

for i in range(n):
    if a[i] < 1 or a[i] > n or a[i] in b:
        result = i + 1
        break
    b.append(a[i])

print('Результат:', result)
