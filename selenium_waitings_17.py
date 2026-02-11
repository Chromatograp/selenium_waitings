from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт открывает ровно 5 вкладок на странице, затем возвращает значение нужного элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.7.3/index.html')
    for i in range(5):
        browser.find_element(By.ID, 'summonBtn').click()
    WebDriverWait(browser, poll_frequency=0.01, timeout=50).until(EC.number_of_windows_to_be(5))
    browser.find_element(By.ID, 'passwordBtn').click()
    WebDriverWait(browser, 50).until(EC.alert_is_present())
    password = browser.switch_to.alert.text
    print(password)

