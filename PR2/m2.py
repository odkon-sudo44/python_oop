def task_if9():
    try:
        a = float(input("A = "))
        b = float(input("B = "))
    except ValueError:
        print("A і B мають бути ЧИСЛАМИ!")
        return False
    if a > b:
        a, b = b, a
    print("Нові значення: A =", a, " B =", b)
    return True


def in_region(x, y, a):
    r = a / 2
    inside_circle = x ** 2 + (y + r) ** 2 < r ** 2
    above_diag = y > x - r
    return inside_circle and above_diag


def task_geom9():
    try:
        a = float(input("Сторона квадрата a = "))
        if a <= 0:
            print("Сторона a має бути > 0!")
            return False
        n = int(input("Кількість точок n = "))
        if n <= 0:
            print("n має бути додатним цілим!")
            return False
        count = 0
        for i in range(n):
            x = float(input(f"x{i + 1} = "))
            y = float(input(f"y{i + 1} = "))
            if in_region(x, y, a):
                count += 1
    except ValueError:
        print("Помилка введення: очікується число!")
        return False
    print("Кількість точок у салатовій області:", count)
    return True


def task_series9(e=1e-10, g=1e5):
    n = 1
    u = (n ** 2 + 5) / 2 ** n
    s = u
    while e <= abs(u) <= g:
        n += 1
        u = (n ** 2 + 5) / 2 ** n
        s += u
    if abs(u) < e:
        print(f"Ряд збігається. Сума = {s:.10f} (членів: {n})")
        return True
    print(f"Ряд розбігається: |u{n}| = {abs(u)} > {g}")
    return False
