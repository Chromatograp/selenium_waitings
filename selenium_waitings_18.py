from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается определенного значения заголовка страницы и возвращает значение элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/expectations/3/index.html')
    WebDriverWait(browser, 50).until(EC.element_to_be_clickable((By.ID, 'btn'))).click()
    WebDriverWait(browser, 60).until(EC.title_is('345FDG3245SFD'))
    result = browser.find_element(By.ID, 'result').text
    print(result)