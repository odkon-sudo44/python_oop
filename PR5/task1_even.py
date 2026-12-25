"""ПР5, завдання 1 (варіант 9 - Func9).
Функція Even(K) логічного типу повертає True, якщо K парне.
З її допомогою знайти кількість парних чисел у наборі з 10 цілих чисел.
Виконав: Коноваленко Олександр, група 519.
"""
import tkinter
from tkinter import messagebox


class EvenWindow(tkinter.Frame):
    """Графічний інтерфейс і логіка розв'язання задачі Func9."""

    COUNT = 10  # кількість чисел у наборі

    def __init__(self, parent):
        """Створення і розміщення віджетів."""
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tkinter.BOTH, expand=1)  # фрейм на все вікно
        # рядки і стовпці сітки розтягуються разом з вікном
        for r in range(4):
            self.grid_rowconfigure(r, weight=1)
        for c in range(2):
            self.grid_columnconfigure(c, weight=1)

        self.lb1 = tkinter.Label(
            self, text=f"Введіть {self.COUNT} цілих чисел через пробіл:")
        self.nums_entr = tkinter.Entry(self)  # поле введення набору
        self.but = tkinter.Button(self, text="Порахувати парні",
                                  command=self.calc_even)
        self.res_str = tkinter.StringVar(value="Результат: -")
        self.lb2 = tkinter.Label(self, textvariable=self.res_str)
        self.list_str = tkinter.StringVar(value="")
        self.lb3 = tkinter.Label(self, textvariable=self.list_str)

        self.lb1.grid(row=0, column=0, columnspan=2, sticky=tkinter.NSEW)
        self.nums_entr.grid(row=1, column=0, columnspan=2, sticky=tkinter.NSEW)
        self.but.grid(row=2, column=0, sticky=tkinter.NSEW)
        self.lb2.grid(row=2, column=1, sticky=tkinter.NSEW)
        self.lb3.grid(row=3, column=0, columnspan=2, sticky=tkinter.NSEW)

    @staticmethod
    def Even(K):
        """Повертає True, якщо ціле K парне, інакше False."""
        return K % 2 == 0

    def calc_even(self):
        """Зчитування набору, підрахунок парних чисел, виведення."""
        try:
            nums = [int(s) for s in self.nums_entr.get().split()]
        except ValueError:
            messagebox.showerror("Помилка даних", "Усі значення мають бути ЦІЛИМИ числами!")
            return
        if len(nums) != self.COUNT:  # перевірка кількості чисел
            messagebox.showwarning(
                "Помилка даних",
                f"Потрібно рівно {self.COUNT} чисел, введено {len(nums)}")
            return
        evens = [k for k in nums if self.Even(k)]  # виклик Even для кожного
        self.res_str.set(f"Кількість парних: {len(evens)}")
        self.list_str.set("Парні числа: " + ", ".join(map(str, evens)))


if __name__ == "__main__":
    app = tkinter.Tk()
    app.title("lab5_1-519-v09-Konovalenko-Oleksandr")
    app.geometry("480x200")
    EvenWindow(app)
    app.mainloop()
