# Задание 1: Создание класса Mailing.

# Объявляем класс Mailing
class Mailing:

    # Конструктор класса. Принимает адрес получателя,
    # адрес отправителя, стоимость и трек-номер.
    def __init__(self, to_address, from_address, cost, track):
        # Сохраняем адрес получателя в атрибут to_address
        self.to_address = to_address
        # Сохраняем адрес отправителя в атрибут from_address
        self.from_address = from_address
        # Сохраняем стоимость в атрибут cost
        self.cost = cost
        # Сохраняем трек-номер в атрибут track
        self.track = track
