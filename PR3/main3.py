"""Скрипт ПР3: виклик функцій модуля m3 за вибором користувача."""
import m3

while True:  # повторне виконання до вибору 0
    try:
        choice = int(input("1 - Proc9, 2 - Matrix9, 0 - вихід: "))
    except ValueError:
        print("Введіть номер 0..2!")
        continue
    if choice == 0:
        break
    elif choice == 1:
        m3.task1()
    elif choice == 2:
        m3.task2()
    else:
        print("Невірний номер!")
print("До побачення!")
