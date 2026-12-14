'''
Параметризированный тест с заполнением полей
и проверкой цвета полей после нажатия на кнопку Submit.
'''
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

RED = "rgba(248, 215, 218, 1)"  # #f8d7da
GREEN = "rgba(209, 231, 221, 1)"  # #d1e7dd


@pytest.mark.parametrize(
    "form_data",
    [
        {
            "first-name": "Иван",
            "last-name": "Петров",
            "address": "Ленина, 55-3",
            "e-mail": "test@skypro.com",
            "phone": "+7985899998787",
            "zip-code": "",
            "city": "Москва",
            "country": "Россия",
            "job-position": "QA",
            "company": "SkyPro",
        },
    ],
)
def test_filling_out_form(form_data):
    driver = webdriver.Edge()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
        )

        for field, value in form_data.items():
            input_field = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, f"input[name='{field}']"))
            )
            assert input_field.is_enabled(), "Поле ввода должно быть активным"
            input_field.clear()
            input_field.send_keys(value)
            assert input_field.get_attribute("value") == value

        # Нажимаем кнопку Submit
        submit_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[type='submit']")
            )
        )
        submit_button.click()

        # Дожидаемся подсветки: у zip-code появился класс alert-danger
        element = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".alert.alert-danger#zip-code")
            )
        )
        assert element.is_displayed()

        # Дополнительно: проверяем именно красный цвет подсветки
        assert element.value_of_css_property("background-color") == RED

        valid_fields = [
            ".alert.alert-success#first-name",
            ".alert.alert-success#last-name",
            ".alert.alert-success#address",
            ".alert.alert-success#e-mail",
            ".alert.alert-success#phone",
            ".alert.alert-success#city",
            ".alert.alert-success#country",
            ".alert.alert-success#job-position",
            ".alert.alert-success#company",
        ]

        for field_id in valid_fields:
            field = driver.find_element(By.CSS_SELECTOR, field_id)
            classes = field.get_attribute("class")
            assert "alert-success" in classes, (
                f"Поле {field_id}: "
                f"ожидался класс 'alert-success', "
                f"получили '{classes}'"
            )
            assert field.value_of_css_property("background-color") == GREEN

    finally:
        driver.quit()
