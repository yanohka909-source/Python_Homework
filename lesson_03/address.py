# Задание 1: Создание класса Address.

# Объявляем класс Address
class Address:

    # Конструктор класса. Принимает индекс, город, улицу, дом, квартиру.
    def __init__(self, index, city, street, house, apartment):
        # Сохраняем индекс в атрибут index
        self.index = index
        # Сохраняем город в атрибут city
        self.city = city
        # Сохраняем улицу в атрибут street
        self.street = street
        # Сохраняем дом в атрибут house
        self.house = house
        # Сохраняем квартиру в атрибут apartment
        self.apartment = apartment
