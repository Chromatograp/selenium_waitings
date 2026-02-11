from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

# Скрипт нажимает кнопки сайта, используя явное ожидание перед каждым кликом

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.1.1/index.html')
    buttons = browser.find_element(By.CLASS_NAME, 'button-container').find_elements(By.TAG_NAME, 'div')
    password = []
    for button in buttons:
        WebDriverWait(button, 15).until(EC.element_to_be_clickable((By.TAG_NAME, 'button'))).click()
        time.sleep(15)
        password.append(browser.find_element(By.ID, 'message').text)
    print(''.join(password))
