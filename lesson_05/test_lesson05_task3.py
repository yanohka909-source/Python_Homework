# Импортируем webdriver для управления браузером
from selenium import webdriver
# Импортируем By для поиска элементов по разным стратегиям
from selenium.webdriver.common.by import By


# Объявляем функцию теста
def test_multiple_elements():
    # Создаём экземпляр драйвера Chrome (открывается окно браузера)
    driver = webdriver.Chrome()

    try:
        # Шаг 1. Открываем страницу со ссылками
        driver.get("https://httpbin.qa-territory.online/links/10")

        # Шаг 2. Находим все ссылки на странице (тег <a>)
        links = driver.find_elements(By.TAG_NAME, "a")

        # Шаг 3. Проверяем, что количество ссылок равно 9
        assert len(links) == 9

        # Шаг 4. Проверяем, что все ссылки отображаются на странице
        for link in links:
            assert link.is_displayed()

        # Шаг 5. Проверяем, что текст первой ссылки содержит "1"
        assert "1" in links[0].text

    finally:
        # Закрываем браузер в любом случае (даже если тест упал)
        driver.quit()
