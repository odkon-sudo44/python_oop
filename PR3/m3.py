"""Модуль m3 - Практична робота №3, варіант 9.
Завдання 1: Proc9 (AddLeftDigit). Завдання 2: Matrix 9 (numpy).
Виконав: Коноваленко Олександр, група 519.
"""
import numpy as np


# ---------------------- Завдання 1 (Proc9) ----------------------
def AddLeftDigit(D, K):
    """Додає до цілого додатного числа K (0 < K < 1000) зліва цифру D
    (1..9) і повертає отримане число."""
    if not (isinstance(D, int) and isinstance(K, int)):
        raise TypeError("D і K мають бути цілими")
    if not 1 <= D <= 9:
        raise ValueError("D має бути в діапазоні 1..9")
    if not 0 < K < 1000:
        raise ValueError("K має бути в діапазоні 0 < K < 1000")
    # len(str(K)) - кількість цифр K, цифра D стає старшим розрядом
    return D * 10 ** len(str(K)) + K


def add_digits(in_lst):
    """На вході список [K, D1, D2], на виході - список результатів
    послідовного додавання зліва D1, а потім D2."""
    k, d1, d2 = in_lst
    first = AddLeftDigit(d1, k)  # K з цифрою D1 зліва
    # друге додавання застосовуємо до ВЖЕ отриманого числа;
    # результат може бути >= 1000, тому перевірку K робимо лише для
    # вихідного числа - тут дописуємо цифру напряму
    if not 1 <= d2 <= 9:
        raise ValueError("D2 має бути в діапазоні 1..9")
    second = d2 * 10 ** len(str(first)) + first
    return [first, second]


def task1():
    """Введення K, D1, D2, виклик add_digits, виведення результатів."""
    try:
        in_data = [int(x) for x in
                   input("Введіть K D1 D2 через пробіл: ").split()]
        if len(in_data) != 3:
            raise ValueError("потрібно рівно три числа")
        out_data = add_digits(in_data)
    except ValueError as err:
        print("Помилка даних:", err)
    except TypeError as err:
        print("Помилка типу:", err)
    else:
        print("Після додавання D1:", out_data[0])
        print("Після додавання D2:", out_data[1])


# ---------------------- Завдання 2 (Matrix 9) ----------------------
def task2():
    """Зовнішня функція (без параметрів): запит імені файлу,
    виклик внутрішньої функції, виведення результатів."""

    def process(filename):
        """Внутрішня функція: читає матрицю M x N з файлу,
        повертає (номер рядка з найбільшою сумою, ця сума,
        матриця з відсортованими за зростанням рядками)."""
        matrix = np.loadtxt(filename, ndmin=2)  # читання матриці numpy
        sums = matrix.sum(axis=1)               # суми елементів рядків
        idx = int(np.argmax(sums))              # індекс рядка з макс. сумою
        sorted_m = np.sort(matrix, axis=1)      # сортування кожного рядка
        return idx + 1, sums[idx], sorted_m     # номер рядка з 1

    name = input("Ім'я файлу з матрицею [matrix.txt]: ").strip() or "matrix.txt"
    try:
        row, s, sorted_m = process(name)
    except FileNotFoundError:
        print("Файл не знайдено:", name)
    except ValueError:
        print("Невірний формат даних у файлі!")
    else:
        print("Рядок з найбільшою сумою:", row, " сума =", s)
        print("Матриця, відсортована по рядках за зростанням:")
        print(sorted_m)
