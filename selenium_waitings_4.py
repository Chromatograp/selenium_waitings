from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт переходит по ссылке, ожидает изменения ссылки на установленное значение, а затем возвращает значение нужного элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.4.3/index.html')
    links = browser.find_elements(By.TAG_NAME, 'a')
    links[4].click()
    WebDriverWait(browser, 30).until(EC.url_to_be(('https://parsinger.ru/selenium/9/9.4.3/final.html?key=secure')))
    print(browser.find_element(By.ID, 'password').text)