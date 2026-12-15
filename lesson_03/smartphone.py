# Задание 2: Создание класса Smartphone

# Объявляем класс Smartphone
class Smartphone:

    # Конструктор класса. Принимает марку, модель и абонентский номер
    def __init__(self, brand, model, phone_number):
        # Сохраняем марку в атрибут brand
        self.brand = brand
        # Сохраняем модель в атрибут model
        self.model = model
        # Сохраняем номер телефона в атрибут phone_number
        self.phone_number = phone_number
