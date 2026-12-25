"""Практична робота №4. Реалізація класу і робота з об'єктами.
Варіант 9: список з трьох точок, відстань між першою і третьою,
пересунути другу точку на 30 вправо.
Виконав: Коноваленко Олександр, група 519.
"""
import math
import matplotlib.pyplot as plt


class Point_9:
    """Точка на площині з координатами в межах [-100, 100]."""

    count = 0  # змінна класу: кількість створених екземплярів

    def __init__(self, x=0.0, y=0.0):
        """Конструктор з двома параметрами за замовчуванням."""
        self.x = x  # запис через сеттер (з перевіркою меж)
        self.y = y
        Point_9.count += 1  # збільшуємо лічильник екземплярів

    def __del__(self):
        """Деструктор: виводить повідомлення і зменшує лічильник."""
        Point_9.count -= 1
        print(f"Точку ({self.__x}, {self.__y}) видалено")

    # ---- властивість x: прихована змінна __x, геттер і сеттер ----
    @property
    def x(self):
        """Геттер координати x."""
        return self.__x

    @x.setter
    def x(self, value):
        """Сеттер x: значення в межах [-100, 100], інакше 0."""
        value = float(value)
        self.__x = value if -100 <= value <= 100 else 0.0

    # ---- властивість y ----
    @property
    def y(self):
        """Геттер координати y."""
        return self.__y

    @y.setter
    def y(self, value):
        """Сеттер y: значення в межах [-100, 100], інакше 0."""
        value = float(value)
        self.__y = value if -100 <= value <= 100 else 0.0

    @classmethod
    def get_count(cls):
        """Метод класу: повертає кількість створених екземплярів."""
        return cls.count

    def move(self, dx, dy):
        """Зсуває точку на dx по осі x і на dy по осі y
        (нові координати також проходять перевірку в сеттерах)."""
        self.x = self.x + dx
        self.y = self.y + dy

    def distance(self, other):
        """Відстань між цією точкою та іншою точкою."""
        return math.hypot(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


def input_point(i, default):
    """Зчитує координати i-ї точки; порожнє введення - значення за замовч."""
    while True:
        text = input(f"Точка {i} - x y (Enter = {default[0]} {default[1]}): ")
        if not text.strip():
            return Point_9(*default)
        try:
            x, y = map(float, text.split())
            return Point_9(x, y)
        except ValueError:
            print("Введіть два числа через пробіл!")


def plot_points(ax, points, title):
    """Відображає точки списку на осях matplotlib."""
    xs = [p.x for p in points]
    ys = [p.y for p in points]
    ax.plot(xs, ys, "o--", color="tab:blue")
    for i, p in enumerate(points, start=1):  # підписи точок
        ax.annotate(f"P{i}{p}", (p.x, p.y), textcoords="offset points",
                    xytext=(5, 5))
    ax.set_title(title)
    ax.set_xlim(-110, 110)
    ax.set_ylim(-110, 110)
    ax.grid(True)


def save_points(points, filename="points.txt"):
    """Зберігає координати у файл у форматі для непарних варіантів:
    номер: координата_х; координата_у"""
    with open(filename, "w", encoding="utf-8") as f:
        for i, p in enumerate(points, start=1):
            f.write(f"{i}: {p.x}; {p.y}\n")


def main():
    """Основний сценарій роботи з об'єктами (завдання 2-4)."""
    defaults = [(-40, 20), (10, -30), (60, 50)]
    # Завдання 2: створюємо список з трьох точок
    points = [input_point(i + 1, d) for i, d in enumerate(defaults)]
    print("Створено точок:", Point_9.get_count())
    for i, p in enumerate(points, start=1):
        print(f"P{i} = {p}")

    # відстань між першою і третьою точками
    print(f"Відстань між P1 і P3: {points[0].distance(points[2]):.3f}")

    # Завдання 3: графік до змін і після змін
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
    plot_points(ax1, points, "До змін")
    points[1].move(30, 0)  # пересунути другу точку на 30 вправо
    print("P2 після зсуву на 30 вправо:", points[1])
    plot_points(ax2, points, "Після зсуву P2 на 30 вправо")
    fig.tight_layout()
    fig.savefig("points_plot.png")

    # Завдання 4: збереження координат у файл
    save_points(points)
    print("Координати збережено у points.txt")
    plt.show()

    # видалення об'єктів - спрацьовує деструктор
    del points, p


if __name__ == "__main__":
    main()
    print("Залишилось точок:", Point_9.get_count())
