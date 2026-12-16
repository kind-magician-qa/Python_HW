import pytest
from selenium import webdriver

from pages.shop_page import LoginPage, ProductsPage, CartPage, CheckoutPage


# Фикстура: запускает и закрывает браузер Firefox
@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


def test_shop_total(driver):
    login_page = LoginPage(driver)
    login_page.open()  # Открыть сайт магазина
    login_page.login("standard_user", "secret_sauce")  # Авторизоваться

    products_page = ProductsPage(driver)
    products_page.add_1_to_cart()  # добавить Sauce Labs Backpack
    products_page.add_2_to_cart()  # Sauce Labs Bolt T-Shirt
    products_page.add_3_to_cart()  # Sauce Labs Onesie
    products_page.go_to_cart()  # Перейти в корзину

    cart_page = CartPage(driver)
    assert cart_page.get_items_count() == 3  # Проверка содержимого корзины: 3 товара
    cart_page.click_checkout()  # Нажать кнопку Checkout

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_form("Имя", "Фамилия", "190000")  # Заполнить форму своими данными
    total = checkout_page.get_total()  # Прочитать итоговую стоимость со страницы

    # Проверить, что итоговая сумма равна $58.29
    assert total == "Total: $58.29", f"Ожидалась 'Total: $58.29', получено: {total}"
