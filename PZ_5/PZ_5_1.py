# Вариант 21. Задание 1.
# Составить функцию для суммирования числового ряда.


def sum_numbers(n):
    result = 0
    for i in range(1, n + 1):
        result += i
    return result


try:
    n = int(input('Введите количество чисел: '))
    print('Сумма ряда:', sum_numbers(n))
except ValueError:
    print('Введите целое число.')
