from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт нажимает кнопку сайта и ожидает, пока заголовок не примет нужное значение, затем возвращает содержимое элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.2.1/index.html')
    browser.find_element(By.CLASS_NAME, 'cyber-button__text').click()
    WebDriverWait(browser, 30).until(EC.title_is(('Access Granted')))
    print(browser.find_element(By.ID, 'password').text)
