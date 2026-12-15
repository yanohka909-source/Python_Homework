# Импортируем класс Address из файла address.py
from address import Address
# Импортируем класс Mailing из файла mailing.py
from mailing import Mailing

# Создаём адрес отправителя — индекс, город, улица, дом, квартира
from_addr = Address("123456", "Москва", "Тверская", "10", "5")

# Создаём адрес получателя — индекс, город, улица, дом, квартира
to_addr = Address("654321", "Санкт-Петербург", "Невский", "20", "12")

# Создаём отправление. Порядок аргументов:
# to_address, from_address, cost, track
mailing = Mailing(to_addr, from_addr, 350, "TR123456789")

# Выводим отправление в нужном формате
print(
    f"Отправление {mailing.track} из "
    f"{mailing.from_address.index}, {mailing.from_address.city}, "
    f"{mailing.from_address.street}, {mailing.from_address.house} - "
    f"{mailing.from_address.apartment} в "
    f"{mailing.to_address.index}, {mailing.to_address.city}, "
    f"{mailing.to_address.street}, {mailing.to_address.house} - "
    f"{mailing.to_address.apartment}. Стоимость {mailing.cost} рублей"
)
