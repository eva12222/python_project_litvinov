# Вариант 21. Задание 1.
# Дан список размера N и числа K и L (1 < K < L < N).
# Найти сумму элементов списка, кроме элементов
# с номерами от K до L включительно.

import random

n = int(input('Введите N: '))
k = int(input('Введите K: '))
l = int(input('Введите L: '))

if 1 < k < l < n:
    a = []
    for i in range(n):
        a.append(random.randint(0, 100))

    print('Исходный список:', a)

    result = 0
    for i in range(n):
        if i < k - 1 or i > l - 1:
            result += a[i]

    print('Сумма элементов:', result)
else:
    print('Условие 1 < K < L < N не выполнено.')
