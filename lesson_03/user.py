# Задание 1: Создание класса User

# Объявляем класс User
class User:

    # Конструктор класса. Принимает имя и фамилию
    def __init__(self, first_name, last_name):
        # Сохраняем имя в атрибут first_name
        self.first_name = first_name
        # Сохраняем фамилию в атрибут last_name
        self.last_name = last_name

    # Метод, который печатает имя
    def print_first_name(self):
        print(self.first_name)

    # Метод, который печатает фамилию
    def print_last_name(self):
        print(self.last_name)

    # Метод, который печатает имя и фамилию вместе
    def print_full_name(self):
        print(f"{self.first_name} {self.last_name}")
