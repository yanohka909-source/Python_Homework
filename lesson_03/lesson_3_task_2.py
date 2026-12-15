# Импортируем класс Smartphone из файла smartphone.py
from smartphone import Smartphone

# Создаём пустой список catalog для хранения телефонов
catalog = []

# Наполняем список пятью разными экземплярами класса Smartphone
catalog.append(Smartphone("Apple", "iPhone 15", "+79991234567"))
catalog.append(Smartphone("Samsung", "Galaxy S24", "+79001112233"))
catalog.append(Smartphone("Xiaomi", "Redmi Note 13", "+79112223344"))
catalog.append(Smartphone("Google", "Pixel 8", "+79223334455"))
catalog.append(Smartphone("Huawei", "P60 Pro", "+79334445566"))

# Цикл for перебирает все телефоны в каталоге и печатает их в нужном формате
for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
