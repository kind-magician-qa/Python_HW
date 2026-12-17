from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SlowCalculatorPage:
    URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    DELAY_FIELD = (By.ID, "delay")
    CLEAR_BUTTON = (By.CSS_SELECTOR, ".clear")
    SCREEN_FIELD = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver, url=None):
        self.driver = driver
        self.url = url or self.URL

    def open(self):
        """Открывает страницу калькулятора."""
        self.driver.get(self.url)

    def _locator_by_text(self, text, operator=False):
        """Возвращает локатор кнопки по её тексту (цифра, точка, оператор или =)."""
        if operator:
            classes = ("operator", "btn", "btn-outline-success")
        elif text == "=":
            classes = ("btn", "btn-outline-warning")
        else:
            classes = ("btn", "btn-outline-primary")

        class_conditions = "".join(f" and contains(@class, '{c}')" for c in classes)
        return (
            By.XPATH,
            f"//span[{class_conditions.lstrip(' and ')}][normalize-space()='{text}']",
        )

    def set_delay(self, seconds):
        """Устанавливает время задержки в поле #delay."""
        delay_input = self.driver.find_element(*self.DELAY_FIELD)
        delay_input.clear()
        delay_input.send_keys(str(seconds))

    def click_button(self, text, operator=False):
        """Кликает по кнопке с указанным текстом (например, '7', '+', '=')."""
        locator = self._locator_by_text(text, operator)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def enter_expression(self, tokens):
        """
        Вводит выражение последовательно.
        tokens: список вида ["7", "+", "8", "="]
        """
        for token in tokens:
            self.click_button(token, operator=token in "+-×÷")

    def clear(self):
        """Нажимает кнопку очистки (C)."""
        self.driver.find_element(*self.CLEAR_BUTTON).click()

    def get_screen_text(self):
        """Возвращает текст из поля результата (.screen)."""
        return self.driver.find_element(*self.SCREEN_FIELD).text

    def wait_for_result(self, expected_text, delay_seconds):
        """
        Ждёт, пока в поле .screen появится expected_text
        (задержка калькулятора до 45 секунд, поэтому таймаут = delay_seconds + 1).
        Возвращает финальный текст экрана.
        """
        wait = WebDriverWait(self.driver, delay_seconds + 1)
        wait.until(
            EC.text_to_be_present_in_element(self.SCREEN_FIELD, expected_text)
        )
        return self.get_screen_text()
