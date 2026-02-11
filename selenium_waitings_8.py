from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления конкретного элемента и выводит его значение в консоль

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.5.1/index.html')
    locator = (By.ID, 'order-number')
    element = WebDriverWait(browser, 30).until(EC.all_of(EC.presence_of_element_located(locator), EC.visibility_of_element_located(locator)))
    id = browser.find_element(By.ID, 'order-number').text
    print(id)