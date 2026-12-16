from lesson_07.PageObject.pages.slow_calculator_page import SlowCalculatorPage


def test_slow_calculator(driver):
    page = SlowCalculatorPage(driver)
    page.open()
    page.set_delay(45)
    page.enter_expression(["7", "+", "8", "="])
    result = page.wait_for_result("15", 45)
    assert result == "15"