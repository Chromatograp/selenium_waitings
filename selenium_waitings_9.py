from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления конкретного элемента, в том числе видимости, и выводит значение нужного блока в консоль

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.5.2/index.html')
    locator = (By.ID, 'ghost-button')
    element = WebDriverWait(browser, 30).until(EC.all_of(EC.presence_of_element_located(locator), EC.visibility_of_element_located(locator)))
    browser.find_element(By.ID, 'ghost-button').click()
    print(browser.find_element(By.ID, 'password-display').text)