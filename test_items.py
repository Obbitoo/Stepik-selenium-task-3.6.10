from selenium.webdriver.common.by import By
from time import sleep
from selenium.common.exceptions import NoSuchElementException


def test_add_to_cart_button_exists(browser):
    browser.get("http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")

    try:
        our_button = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"].btn.btn-primary')
        text = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"].btn.btn-primary').text
        sleep(10)  # Задержка для тех, кто проверяет

    except NoSuchElementException:
        assert False, 'Кнопка не найдена'

    else:
        print('\nТест пройден успешно!'  # Необязательный вывод, он больше для отладки
              f'\nТекст кнопки: {text}'
              f'\nСам объект кнопки: {our_button} (Опциональная проверка)')
