from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается определенного значения заголовка страницы и возвращает название заголовка

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/expectations/4/index.html')
    WebDriverWait(browser, 50).until(EC.element_to_be_clickable((By.ID, 'btn'))).click()
    title = WebDriverWait(browser, poll_frequency=0.1, timeout=60).until(EC.title_contains('JK8HQ'))
    if title:
        print(browser.title)