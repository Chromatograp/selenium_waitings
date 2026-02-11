from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления определенного атрибута у элемента, кликает по элементу, и возвращает текст другого элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.6.3/index.html')
    locator = (By.ID, 'main-image')
    password = (By.ID, 'password')
    WebDriverWait(browser, 50).until(EC.text_to_be_present_in_element_attribute(locator, 'src', 'success'))
    browser.find_element(By.ID, 'main-image').click()
    WebDriverWait(browser, 50).until(EC.visibility_of_element_located(password))
    print(browser.find_element(By.ID, 'password').text)