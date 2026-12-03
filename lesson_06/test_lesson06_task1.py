from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    try:
        # 1. Откройте страницу
        # https://the-internet.herokuapp.com/dynamic_loading/2
        driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
        # 2. Найдите и нажмите на кнопку "Start"
        button_start = driver.find_element(By.CSS_SELECTOR, "div[id='start'] button")
        button_start.click()
        # 3. Дождитесь появления текста "Hello World!"
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "div[id='finish'] h4"), "Hello World!")
        )
        message_element = driver.find_element(
            By.XPATH, "//h4[normalize-space()='Hello World!']")
        # 4. Сделайте скриншот страницы
        driver.save_screenshot("lesson_06/screenshots/test_dynamic_loading.png")
        # 5. Проверьте, что появившийся текст равен "Hello World!"
        assert message_element.text == "Hello World!", "Сообщение 'Hello World!' не появилось"

    finally:
        driver.quit()
