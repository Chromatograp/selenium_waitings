from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт переходит по ссылке, ожидает изменения ссылки, а затем возвращает значение нужного элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.4.4/index.html')
    browser.find_element(By.CLASS_NAME, 'btn').click()
    current_url = browser.current_url
    WebDriverWait(browser, 30).until(EC.url_changes(url=current_url))
    print(browser.find_element(By.ID, 'password').text)