# Импортируем webdriver для управления браузером
from selenium import webdriver
# Импортируем By для поиска элементов по разным стратегиям
from selenium.webdriver.common.by import By


# Объявляем функцию теста
def test_navigation():
    # Создаём экземпляр драйвера Chrome (открывается окно браузера)
    driver = webdriver.Chrome()

    try:
        # Шаг 1. Открываем страницу
        driver.get("https://httpbin.qa-territory.online")

        # Шаг 2. Находим ссылку по точному тексту "HTML Form" и кликаем по ней
        driver.find_element(By.LINK_TEXT, "HTML Form").click()

        # Шаг 3. Проверяем, что URL изменился и заканчивается на /forms/post
        assert driver.current_url.endswith("/forms/post")

        # Шаг 4. Возвращаемся назад на главную страницу
        driver.back()

        # Шаг 5. Проверяем, что вернулись на исходный URL
        assert driver.current_url == "https://httpbin.qa-territory.online/"

    finally:
        # Закрываем браузер в любом случае (даже если тест упал)
        driver.quit()
