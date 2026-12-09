'''
Калькулятор
'''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_slow_calculator(driver):
    driver = webdriver.Chrome()
    # 1. Открываем страницу в Google Chrome
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
    )

    # 2. Вводим значение 45 в поле задержки
    #   Находим элемент по селектору (CSS_SELECTOR, "#delay")
    #   и присваиваем для него переменную (delay_input)
    delay_input = driver.find_element(By.CSS_SELECTOR, "#delay")
    #   Очищаем поле перед вводом, чтобы исключить ошибку ввода
    delay_input.clear()
    #   Вводим текст в поле
    delay_input.send_keys("46")

    # 3. Нажимаем кнопки последовательно 7 + 8 =
    for key in ["7", "+", "8", "="]:
        driver.find_element(By.XPATH, f"//span[text()='{key}']").click()

    # 4. Ждём до 46 секунд (45 + запас на запуск расчёта),
    #    пока в экране .screen появится результат 15
    WebDriverWait(driver, 46).until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), "15")
    )

    screen_text = driver.find_element(By.CSS_SELECTOR, ".screen").text
    assert screen_text == "15", f"Ожидали 15, получили: {screen_text}"
