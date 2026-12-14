'''
Авторизация пользователя по логину и паролю.
Покупка трех товаров через корзину
и заполнение формы пользователя своими данными.
Выход из браузера.
Сверка итоговой суммы.
'''
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://www.saucedemo.com/"
EXPECTED_TOTAL = "$58.29"

# === Данные покупателя можно менять здесь ===
USER_DATA = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "postalCode": "196600",
}


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


def test_purchase_total(driver):
    # 1. Открыть сайт магазина
    driver.get(BASE_URL)

    # 2. Авторизоваться как standard_user
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_contains("/inventory.html"))

    # 3. Добавить в корзину три товара по их id на странице
    product_ids = [
        "add-to-cart-sauce-labs-backpack",
        "add-to-cart-sauce-labs-bolt-t-shirt",
        "add-to-cart-sauce-labs-onesie",
    ]
    for product_id in product_ids:
        driver.find_element(By.ID, product_id).click()

    # 4. Перейти в корзину
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # 5. Нажать Checkout
    driver.find_element(By.ID, "checkout").click()

    # 6. Заполнить форму: имя, фамилия, почтовый индекс

    for field, value in USER_DATA.items():
        input_field = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, f"input[data-test='{field}']")
            )
        )
        input_field.clear()
        input_field.send_keys(value)

    # 7. Нажать кнопку Continue
    driver.find_element(By.ID, "continue").click()

    # 8. Прочитать со страницы итоговую стоимость (Total)
    total_text = driver.find_element(
        By.CSS_SELECTOR, ".summary_total_label"
    ).text  # формат строки: "Total: $58.29"
    total = total_text.split(":")[1].strip()

    # 9. Закрыть браузер
    driver.close()

    # 10. Проверить, что итоговая сумма равна $58.29
    assert total == EXPECTED_TOTAL, (
        f"Итоговая сумма не совпала: "
        f"ожидалось {EXPECTED_TOTAL}, получено {total}"
    )
