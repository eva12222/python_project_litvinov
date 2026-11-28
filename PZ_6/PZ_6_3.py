# Вариант 21. Задание 3.
# Дано множество A из N точек на плоскости и точка B.
# Найти точку множества A, наиболее близкую к точке B.
# Абсциссы и ординаты хранить в отдельных списках.

n = int(input('Введите количество точек: '))

if n > 0:
    x = []
    y = []

    for i in range(n):
        print('Точка', i + 1)
        x.append(float(input('Введите x: ')))
        y.append(float(input('Введите y: ')))

    xb = float(input('Введите x точки B: '))
    yb = float(input('Введите y точки B: '))

    print('Список абсцисс:', x)
    print('Список ординат:', y)

    minimum = ((x[0] - xb) ** 2 + (y[0] - yb) ** 2) ** 0.5
    index = 0

    for i in range(n):
        r = ((x[i] - xb) ** 2 + (y[i] - yb) ** 2) ** 0.5
        if r < minimum:
            minimum = r
            index = i

    print('Ближайшая точка:', x[index], y[index])
    print('Расстояние:', minimum)
else:
    print('Количество точек должно быть положительным.')
