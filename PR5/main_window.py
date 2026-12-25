"""ПР5, завдання 2 (варіант 9). Вікно для створення файлу даних,
читання і побудови графіка перехідного процесу.
Модель (табл. 2, №9) - електродвигун (коливальна ланка):
y[k] = 2(1 - xi*T0/T) y[k-1] + (2 xi T0/T - 1 - T0^2/T^2) y[k-2]
       + K T0^2/T^2 * U,   y[0] = y[1] = 0
y - кутова швидкість ω, рад/с;  U - напруга, В.
Роздільник у файлі (непарний варіант): '#'.
"""
import tkinter
from tkinter import messagebox
from tkinter.filedialog import askopenfilename, asksaveasfilename
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

SEP = "#"  # роздільник для непарного варіанту


class MainWindow(tkinter.Frame):
    """Головне вікно: параметри моделі, кнопки, графік."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tkinter.BOTH, expand=1)
        self.x = []  # масив аргументу (час)
        self.y = []  # масив значень функції

        # A. змінні Tkinter з початковими значеннями параметрів варіанту 9
        self.params = {
            "T, c": tkinter.DoubleVar(value=0.3),
            "K": tkinter.DoubleVar(value=2.0),
            "ξ": tkinter.DoubleVar(value=1.5),
            "U, В": tkinter.DoubleVar(value=1.0),
            "Час моделювання, c": tkinter.DoubleVar(value=6.0),
            "N точок": tkinter.IntVar(value=600),
        }
        # панель параметрів: мітка + поле введення для кожного
        panel = tkinter.Frame(self)
        panel.grid(row=0, column=0, sticky=tkinter.NSEW)
        for i, (name, var) in enumerate(self.params.items()):
            tkinter.Label(panel, text=name).grid(row=i, column=0, sticky="e")
            tkinter.Entry(panel, textvariable=var, width=10).grid(
                row=i, column=1, sticky="we")
        panel.grid_columnconfigure(1, weight=1)

        # кнопки
        buttons = tkinter.Frame(self)
        buttons.grid(row=0, column=1, sticky=tkinter.NSEW)
        for i, (text, cmd) in enumerate([
                ("Створити файл", self.create_file),
                ("Відкрити файл", self.open_file),
                ("Мін / макс", self.show_minmax),
                ("Показати графік", self.show_plot)]):
            tkinter.Button(buttons, text=text, command=cmd).grid(
                row=i, column=0, sticky=tkinter.NSEW)
            buttons.grid_rowconfigure(i, weight=1)
        buttons.grid_columnconfigure(0, weight=1)

        self.info = tkinter.StringVar(value="Файл не завантажено")
        tkinter.Label(self, textvariable=self.info, anchor="w").grid(
            row=1, column=0, columnspan=2, sticky="we")

        # розтягування сітки: графік займає основну частину вікна
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.canvas = None

    def calculate(self):
        """Обчислення масивів t[k], y[k] за рекурентною формулою."""
        T = self.params["T, c"].get()
        K = self.params["K"].get()
        xi = self.params["ξ"].get()
        U = self.params["U, В"].get()
        t_end = self.params["Час моделювання, c"].get()
        n = self.params["N точок"].get()
        if T <= 0 or t_end <= 0 or not 20 <= n <= 1000:
            raise ValueError("T > 0, час > 0, N у межах 20..1000")
        t0 = t_end / n  # крок дискретизації
        y = [0.0, 0.0]  # початкові умови y[0] = y[1] = 0
        a1 = 2 * (1 - xi * t0 / T)
        a2 = 2 * xi * t0 / T - 1 - t0 ** 2 / T ** 2
        b = K * t0 ** 2 / T ** 2
        for k in range(2, n + 1):
            y.append(a1 * y[k - 1] + a2 * y[k - 2] + b * U)
        t = [k * t0 for k in range(n + 1)]
        return t, y

    def create_file(self):
        """B. Запис файлу з двома стовпцями: час # значення."""
        try:
            t, y = self.calculate()
        except (ValueError, tkinter.TclError) as err:
            messagebox.showerror("Помилка параметрів", str(err))
            return
        name = asksaveasfilename(defaultextension=".txt",
                                 filetypes=(("Text files", "*.txt"),))
        if not name:  # користувач натиснув «Скасувати»
            return
        try:
            with open(name, "w", encoding="utf-8") as f:
                for tk_, yk in zip(t, y):
                    f.write(f"{tk_:.5f}{SEP}{yk:.6f}\n")
        except OSError as err:
            messagebox.showerror("Помилка файлу", str(err))
            return
        self.info.set(f"Файл створено: {name}")

    def open_file(self):
        """C. Зчитування масивів даних з файлу."""
        name = askopenfilename(filetypes=(("Text files", "*.txt"),
                                          ("All files", "*.*")))
        if not name:
            return
        self.load(name)

    def load(self, name):
        """Розбір рядків файлу у масиви x, y."""
        x, y = [], []
        try:
            with open(name, encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        a, b = line.split(SEP)
                        x.append(float(a))
                        y.append(float(b))
        except (OSError, ValueError):
            messagebox.showerror("Помилка даних", "Невірний формат файлу!")
            return False
        if not x:
            messagebox.showerror("Помилка даних", "Файл порожній!")
            return False
        self.x, self.y = x, y
        self.info.set(f"Завантажено {len(x)} точок з {name}")
        return True

    def show_minmax(self):
        """D. Мінімальні / максимальні значення аргументу і функції."""
        if not self.x:
            messagebox.showwarning("Немає даних", "Спочатку відкрийте файл")
            return
        self.info.set(
            f"t: min={min(self.x):.3f}, max={max(self.x):.3f} c;   "
            f"ω: min={min(self.y):.4f}, max={max(self.y):.4f} рад/с")

    def show_plot(self):
        """E. Графік функції з назвою, підписами осей і сіткою."""
        if not self.x:
            messagebox.showwarning("Немає даних", "Спочатку відкрийте файл")
            return
        fig = Figure(figsize=(6, 3.5))
        ax = fig.add_subplot(111)
        ax.plot(self.x, self.y, "b")
        ax.set_title("Кутова швидкість обертання електродвигуна ω(t)")
        ax.set_xlabel("t, c")
        ax.set_ylabel("ω, рад/с")
        ax.grid(True)
        fig.tight_layout()
        if self.canvas:  # прибрати попередній графік
            self.canvas.get_tk_widget().destroy()
        self.canvas = FigureCanvasTkAgg(fig, master=self)
        self.canvas.get_tk_widget().grid(row=2, column=0, columnspan=2,
                                         sticky=tkinter.NSEW)
        self.canvas.draw()
