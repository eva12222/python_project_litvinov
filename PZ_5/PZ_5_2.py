# Вариант 21. Задание 2.
# Описать функцию Power1(A, B), вычисляющую A в степени B
# по формуле exp(B * ln(A)). Если A <= 0, вернуть 0.
# Найти числа A, B и C в степени P.

import math


def power1(a, b):
    if a > 0:
        return math.exp(b * math.log(a))
    else:
        return 0


try:
    p = float(input('Введите P: '))
    a = float(input('Введите A: '))
    b = float(input('Введите B: '))
    c = float(input('Введите C: '))

    print('A в степени P:', power1(a, p))
    print('B в степени P:', power1(b, p))
    print('C в степени P:', power1(c, p))
except ValueError:
    print('Введите число.')
