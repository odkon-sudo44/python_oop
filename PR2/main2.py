import m2


def read_choice(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return -1


choice = read_choice("Оберіть завдання 1-3 (0 - ВИХІД): ")
while choice != 0:  
    if choice == 1:
        m2.task_if9()
    elif choice == 2:
        m2.task_geom9()
    elif choice == 3:
        m2.task_series9()
    else:
        print("Невірний номер завдання!")
    choice = read_choice("Оберіть завдання ще раз (0 - ВИХІД): ")
print("До побачення!")
