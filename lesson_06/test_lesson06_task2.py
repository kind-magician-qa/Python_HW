from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        # Откройте страницу https: // gitflic.ru /.
        driver.get("https://gitflic.ru/")

        # Установите cookie пользователя 1.
        driver.add_cookie({
            "name": "SESSION",
            "value": "NmY4MjA2ZTctZDRkMy00NDMwLThiOTktNmRlMWYxZTk0MWJl",
            "domain": "gitflic.ru"
        })
        # Обновите страницу.
        driver.refresh()
        # Перейдите на страницу пользователя 1. https://gitflic.ru/user/vl-kalyagin/
        driver.get("https://gitflic.ru/user/vl-kalyagin/")
        # Явно ждём переход и проверяем исходный URL
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://gitflic.ru/user/vl-kalyagin/"))
        # Сохраните текущий URL.
        current_url_1 = driver.current_url

        # Разлогиньтесь(очистите куки).
        driver.delete_all_cookies()

        # Установите cookie пользователя 2.
        driver.add_cookie({
            "name": "SESSION",
            "value": "ZWUxNjQzZjYtMDZmYy00M2Q2LWEzNmMtMDc2NzUzNzZkYTQ2",
            "domain": "gitflic.ru"
        })
        # Обновите страницу.
        driver.refresh()
        # Перейдите на страницу пользователя 2. https://gitflic.ru/user/voland/
        driver.get("https://gitflic.ru/user/voland/")
        # Явно ждём переход и проверяем исходный URL
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://gitflic.ru/user/voland/"))
        # Сохраните текущий RL.
        current_url_2 = driver.current_url

        # Проверьте, что URL для пользователя 1 и пользователя 2 различаются.
        assert current_url_1 != current_url_2, (
            f"Неожиданно, URL  не изменился {current_url_1}"
        )
    finally:
        driver.quit()
