from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления определенного атрибута у элемента, получает значение элемента, проверяет его
# в поле для ввода и возвращает значение другого элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.6.4/index.html')
    locator = (By.ID, 'booking-number')
    WebDriverWait(browser, 50).until(EC.element_attribute_to_include(locator, "confirmed"))
    number = browser.find_element(By.ID, 'booking-number').text
    browser.find_element(By.ID, 'booking-input').send_keys(number)
    browser.find_element(By.ID, 'check-button').click()
    print(browser.find_element(By.ID, 'secret-password').text)