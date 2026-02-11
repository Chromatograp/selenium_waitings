from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления определенного элемента на странице и передает его значение

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/expectations/6/index.html')
    WebDriverWait(browser, 50).until(EC.element_to_be_clickable((By.ID, 'btn'))).click()
    element = WebDriverWait(browser, 50).until(EC.presence_of_element_located((By.CLASS_NAME, 'BMH21YY')))
    print(element.text)