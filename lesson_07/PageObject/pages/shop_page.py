from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    # Страница авторизации
    URL_BASE = "https://www.saucedemo.com/"

    # Локаторы
    USERNAME = (By.ID, "user-name")            # Поле ввода имени пользователя
    PASSWORD = (By.NAME, "password")           # Поле ввода пароля
    LOGIN_BUTTON = (By.ID, "login-button")     # Кнопка входа

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # Ожидание до 10 секунд

    # Метод открытия страницы авторизации
    def open(self):
        self.driver.get(self.URL_BASE)

    # Методы для ввода логина и пароля и нажатия кнопки входа
    def login(self, username, password):
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()


class ProductsPage:
    # Главная страница магазина (каталог товаров)
    URL_SHOP = "https://www.saucedemo.com/inventory.html"

    SHOPING_CART = (By.CLASS_NAME, "shopping_cart_link")  # Иконка корзины, переход на страницу корзины

    ADD_1_TO_CART = (By.ID, "add-to-cart-sauce-labs-backpack")      # Кнопка добавления 1-го товара
    ADD_2_TO_CART = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")  # Кнопка добавления 2-го товара
    ADD_3_TO_CART = (By.ID, "add-to-cart-sauce-labs-onesie")        # Кнопка добавления 3-го товара

    PRICE_01 = 29.99  # Цена первого товара
    PRICE_02 = 15.99  # Цена второго товара
    PRICE_03 = 7.99   # Цена третьего товара

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Методы для добавления товаров в корзину
    def add_1_to_cart(self):
        self.driver.find_element(*self.ADD_1_TO_CART).click()

    def add_2_to_cart(self):
        self.driver.find_element(*self.ADD_2_TO_CART).click()

    def add_3_to_cart(self):
        self.driver.find_element(*self.ADD_3_TO_CART).click()

    # Метод перехода в корзину
    def go_to_cart(self):
        self.driver.find_element(*self.SHOPING_CART).click()


class CartPage:
    # Страница корзины
    URL_CART = "https://www.saucedemo.com/cart.html"

    CHECKOUT_BUTTON = (By.ID, "checkout")  # Кнопка Checkout
    CART_ITEM = (By.CLASS_NAME, "cart_item")  # Товар в корзине

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Метод проверки содержимого корзины: возвращает количество товаров
    def get_items_count(self):
        return len(self.driver.find_elements(*self.CART_ITEM))

    # Методы для нажатия кнопки Checkout
    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()


class CheckoutPage:
    # Страница оформления заказа (шаги 1 и 2)
    URL_CHECKOUT_STEP_ONE = "https://www.saucedemo.com/checkout-step-one.html"

    FIRST_NAME = (By.ID, "first-name")      # Поле ввода имени
    LAST_NAME = (By.ID, "last-name")        # Поле ввода фамилии
    POSTAL_CODE = (By.ID, "postal-code")    # Поле ввода почтового индекса
    CONTINUE_BUTTON = (By.ID, "continue")   # Кнопка Continue (переход к обзору заказа)
    TOTAL = (By.CLASS_NAME, "summary_total_label")  # Итоговая стоимость "Total"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Методы для заполнения формы данными (имя, фамилия, почтовый индекс)
    def fill_form(self, first_name, last_name, postal_code):
        self.driver.find_element(*self.FIRST_NAME).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(postal_code)
        self.driver.find_element(*self.CONTINUE_BUTTON).click()  # Переходим к шагу обзора заказа

    # Метод проверки итоговой стоимости: читает со страницы значение "Total"
    def get_total(self):
        return self.driver.find_element(*self.TOTAL).text  # Например: "Total: $58.29"
