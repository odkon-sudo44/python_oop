"""ПР6. Віконний застосунок для завантаження, обробки, збереження
і відображення растрових зображень (OpenCV + Pillow + tkinter).
Виконав: Коноваленко Олександр, група 519.
"""
import tkinter
from tkinter import messagebox
from tkinter.filedialog import askopenfilename, asksaveasfilename

import cv2
import numpy as np
from PIL import Image, ImageTk


class ImageApp(tkinter.Frame):
    """Головне вікно: вибір методу обробки, параметри, два зображення."""

    METHODS = ["Відтінки сірого", "Розмиття (Gaussian)", "Межі (Canny)",
               "Бінаризація", "Детектування кутів"]

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tkinter.BOTH, expand=1)
        self.src = None     # вихідне зображення (BGR, numpy)
        self.result = None  # оброблене зображення

        # --- панель керування ---
        ctrl = tkinter.Frame(self)
        ctrl.grid(row=0, column=0, columnspan=2, sticky="we")
        tkinter.Button(ctrl, text="Відкрити", command=self.open_image).pack(side="left")
        tkinter.Button(ctrl, text="Зберегти результат", command=self.save_image).pack(side="left")
        tkinter.Label(ctrl, text="  Метод:").pack(side="left")
        self.method = tkinter.StringVar(value=self.METHODS[0])
        tkinter.OptionMenu(ctrl, self.method, *self.METHODS,
                           command=lambda _: self.process()).pack(side="left")

        # повзунки параметрів (призначення залежить від методу)
        self.p1 = tkinter.Scale(ctrl, from_=1, to=255, orient="horizontal",
                                label="Параметр 1", command=lambda _: self.process())
        self.p1.set(100)
        self.p1.pack(side="left", fill="x", expand=1)
        self.p2 = tkinter.Scale(ctrl, from_=1, to=255, orient="horizontal",
                                label="Параметр 2", command=lambda _: self.process())
        self.p2.set(200)
        self.p2.pack(side="left", fill="x", expand=1)

        self.hint = tkinter.StringVar(value="Відкрийте зображення")
        tkinter.Label(self, textvariable=self.hint, anchor="w").grid(
            row=1, column=0, columnspan=2, sticky="we")

        # --- області для зображень ---
        self.left = tkinter.Label(self, text="Оригінал", bg="#ddd")
        self.right = tkinter.Label(self, text="Результат", bg="#ddd")
        self.left.grid(row=2, column=0, sticky="nsew")
        self.right.grid(row=2, column=1, sticky="nsew")
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.bind("<Configure>", lambda _: self.show())  # масштаб при зміні вікна

    # ------------------- робота з файлами -------------------
    def open_image(self):
        """Завантаження зображення з файлу (cv2.imread)."""
        name = askopenfilename(filetypes=(("Images", "*.jpg *.jpeg *.png *.bmp"),
                                          ("All files", "*.*")))
        if name:
            self.load(name)

    def load(self, name):
        # imdecode замість imread - коректно читає шляхи з кирилицею
        data = np.fromfile(name, dtype=np.uint8)
        img = cv2.imdecode(data, cv2.IMREAD_COLOR)
        if img is None:
            messagebox.showerror("Помилка", "Не вдалося прочитати зображення")
            return
        self.src = img
        self.process()

    def save_image(self):
        """Збереження результату у файл (cv2.imencode / imwrite)."""
        if self.result is None:
            messagebox.showwarning("Немає результату", "Спочатку відкрийте зображення")
            return
        name = asksaveasfilename(defaultextension=".png",
                                 filetypes=(("PNG", "*.png"), ("JPEG", "*.jpg")))
        if not name:
            return
        ext = "." + name.rsplit(".", 1)[-1]
        ok, buf = cv2.imencode(ext, self.result)
        if ok:
            buf.tofile(name)
            self.hint.set(f"Збережено: {name}")
        else:
            messagebox.showerror("Помилка", "Не вдалося зберегти файл")

    # ------------------- обробка -------------------
    def process(self):
        """Застосовує вибраний метод OpenCV з параметрами повзунків."""
        if self.src is None:
            return
        m = self.method.get()
        a, b = self.p1.get(), self.p2.get()
        gray = cv2.cvtColor(self.src, cv2.COLOR_BGR2GRAY)
        if m == "Відтінки сірого":
            res = gray
            self.hint.set("cv2.cvtColor(img, COLOR_BGR2GRAY) - параметри не використовуються")
        elif m == "Розмиття (Gaussian)":
            k = a // 4 * 2 + 1  # розмір ядра - непарне число
            res = cv2.GaussianBlur(self.src, (k, k), 0)
            self.hint.set(f"cv2.GaussianBlur: ядро {k}x{k} (параметр 1)")
        elif m == "Межі (Canny)":
            res = cv2.Canny(gray, min(a, b), max(a, b))
            self.hint.set(f"cv2.Canny: пороги {min(a, b)} і {max(a, b)}")
        elif m == "Бінаризація":
            _, res = cv2.threshold(gray, a, 255, cv2.THRESH_BINARY)
            self.hint.set(f"cv2.threshold: поріг {a} (параметр 1)")
        else:
            res = self.src.copy()
            n = max(1, b // 5)
            corners = cv2.goodFeaturesToTrack(gray, n, 0.01, 10)
            if corners is not None:
                for x, y in np.int32(corners).reshape(-1, 2):
                    cv2.circle(res, (int(x), int(y)), 5, (0, 0, 255), -1)
            self.hint.set(f"cv2.goodFeaturesToTrack: до {n} кутів (параметр 2 / 5)")
        self.result = res
        self.show()

    # ------------------- відображення -------------------
    def to_photo(self, img, widget):
        """Перетворює масив OpenCV у PhotoImage під розмір віджета."""
        if img.ndim == 2:
            rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        else:
            rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb)
        w = max(widget.winfo_width(), 50)
        h = max(widget.winfo_height(), 50)
        pil.thumbnail((w, h))  # масштаб зі збереженням пропорцій
        return ImageTk.PhotoImage(pil)

    def show(self):
        if self.src is None:
            return
        self._ph1 = self.to_photo(self.src, self.left)  # посилання, щоб не зник
        self._ph2 = self.to_photo(self.result, self.right)
        self.left.configure(image=self._ph1, text="")
        self.right.configure(image=self._ph2, text="")


if __name__ == "__main__":
    app = tkinter.Tk()
    app.title("lab6-519-v09-Konovalenko-Oleksandr")
    app.geometry("1000x560")
    ImageApp(app)
    app.mainloop()
