# Импортируем класс User из файла user.py
from user import User

# Создаём новый экземпляр класса User и сохраняем в переменную my_user
my_user = User("Иван", "Иванов")

# Вызываем все три метода у объекта my_user
my_user.print_first_name()
my_user.print_last_name()
my_user.print_full_name()
