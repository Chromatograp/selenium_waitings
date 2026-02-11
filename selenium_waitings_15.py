from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select

# Скрипт передает данные, подтверждает действие и возвращает появившийся элемент

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.7.1/index.html')
    browser.find_element(By.ID, 'address').send_keys('Москва, ул. Юных Ленинцев, 60')
    dropdown = browser.find_element(By.ID, 'payment')
    select = Select(dropdown)
    select.select_by_index(1)
    browser.find_element(By.ID, 'submit-order').click()
    spinner = (By.ID, 'spinner')
    WebDriverWait(browser, 50).until(EC.invisibility_of_element_located(spinner))
    WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.ID, 'confirm-address'))).click()
    WebDriverWait(browser, 50).until(EC.invisibility_of_element_located((By.ID, 'modal')))
    browser.find_element(By.ID, 'get-code').click()
    print(browser.find_element(By.ID, 'result').text)
