# Импортируем webdriver для управления браузером
from selenium import webdriver
# Импортируем By для поиска элементов по разным стратегиям
from selenium.webdriver.common.by import By
# Импортируем ожидания для надёжного клика
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Объявляем функцию теста
def test_form_submission():
    # Создаём экземпляр драйвера Chrome
    driver = webdriver.Chrome()

    try:
        # Шаг 1. Открываем страницу формы
        driver.get("https://httpbin.qa-territory.online/forms/post")

        # Шаг 2 и 3. Находим поле ввода custname и вводим имя
        driver.find_element(By.ID, "custname").send_keys("Яна")

        # Шаг 4. Ждём, пока кнопка Submit станет кликабельной, и кликаем
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((
                By.XPATH, "//*[normalize-space(text())='Submit']"))
        )
        submit_button.click()

        # Шаг 5. Проверяем, что URL изменился после нажатия
        assert driver.current_url.endswith("/forms/post/submitted")

    finally:
        # Закрываем браузер в любом случае
        driver.quit()
