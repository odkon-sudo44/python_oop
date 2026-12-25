"""ПР5, завдання 2: запуск програми побудови графіка."""
import tkinter
from main_window import MainWindow

if __name__ == "__main__":
    application = tkinter.Tk()
    # F. заголовок вікна за вимогою методички
    application.title("lab5_2-519-v09-Konovalenko-Oleksandr")
    application.geometry("760x560")
    window = MainWindow(application)
    application.mainloop()
