# Подключает библиотеку pytest 
import pytest
# Импортируем класс из файла string_utils.py
from string_utils import StringUtils

# Первый тест
# capitalize - позитивный
# Вызываем функцию
def test_capitalize_positive():
    # Создаем класс StringUtils
    utils = StringUtils()
    result = utils.capitalize("skypro")
    assert result == "Skypro"

# Граничный тест для capitalize 
# Вызываем функцию
def test_capitalize_empty_string():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод capitalize с пустой строкой
    assert utils.capitalize("") == ""


# Граничный тест для capitalize 
# Вызываем функцию
def test_capitalize_single_char():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод capitalize с одним символом
    assert utils.capitalize("а") == "А"


# capitalize - негативный
# Вызываем функцию
def test_capitalize_none():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Проверяем, что при передаче None возникает ошибка AttributeError
    with pytest.raises(AttributeError):
        utils.capitalize(None)


# Второй тест
# trim - позитивный 
# Вызываем функцию
def test_trim_positive():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Задаем ввод с пробелами в начале строки
    result = utils.trim("   skypro")
    # Выводим получаемое значение при вводе с пробелами
    assert result == "skypro"


# Граничный тест для trim 
# Вызываем функцию
def test_trim_no_spaces():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод trim со строкой без пробелов
    assert utils.trim("skypro") == "skypro"


# Граничный тест для trim 
# Вызываем функцию
def test_trim_only_spaces():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод trim с пробелами в пустой строке
    assert utils.trim("  ") == ""


# trim - негативный 
# Вызываем функцию
def test_trim_none():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Проверяем, что при передаче None возникает ошибка AttributeError
    with pytest.raises(AttributeError):
        utils.trim(None)


# Третий тест
# Тест для contains - позитивный 
# Вызываем функцию
def test_contains_positive():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод contains с символом, который есть в строке
    assert utils.contains("SkyPro", "S") is True


# Тест для contains - негативный 
# Вызываем функцию
def test_contains_false():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод contains с символом, которого нет
    assert utils.contains("SkyPro", "U") is False


# Тест для contains - граничный 
# Вызываем функцию
def test_contains_empty_string():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод contains с пустой строкой
    assert utils.contains("", "S") is False

# Четвертый тест
# Тест для delete_symbol - позитивный 
# Вызываем функцию
def test_delete_symbol_positive():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод delete_symbol c одним удаленным символом
    assert utils.delete_symbol("SkyPro", "k") == "SyPro"


# Тест для delete_symbol - позитивный (удаление подстроки)
# Вызываем функцию
def test_delete_symbol_substring():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод delete_symbol c удаленной подстрокой
    assert utils.delete_symbol("SkyPro", "Pro") == "Sky"


# Тест для delete_symbol - граничный 
# Вызываем функцию
def test_delete_symbol_not_found():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод delete_symbol c символом, которого нет в строке
    assert utils.delete_symbol("SkyPro", "Z") == "SkyPro"


# Тест для delete_symbol - граничный 
# Вызываем функцию
def test_delete_symbol_all():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Вызываем метод delete_symbol со строкой, где символ повторяется
    assert utils.delete_symbol("sss", "s") == ""


# Тест для delete_symbol - негативный 
# Вызываем функцию
def test_delete_symbol_none():
    # Создаем класс StringUtils
    utils = StringUtils()
    # Проверяем, что при передаче None возникает ошибка AttributeError
    with pytest.raises(AttributeError):
        utils.delete_symbol(None, "f")

