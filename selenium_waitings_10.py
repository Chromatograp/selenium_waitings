from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления всех элементов, затем складывает численные значения, полученные из них, и проверяет
# результат в поле для ввода на том же сайте

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.5.3/index.html')
    browser.find_element(By.ID, 'showProducts').click()
    element = WebDriverWait(browser, 30).until(EC.visibility_of_all_elements_located((By.CLASS_NAME, 'product')))
    prices = browser.find_elements(By.CLASS_NAME, 'price')
    price = sum([int(i.text[1:]) for i in prices if i.text[1:].isdigit()])
    browser.find_element(By.ID, 'sumInput').send_keys(price)
    browser.find_element(By.ID, 'checkSum').click()
    WebDriverWait(browser, 30).until(EC.visibility_of_element_located((By.ID, 'secretMessage')))
    print(browser.find_element(By.CLASS_NAME, 'password-content').text)