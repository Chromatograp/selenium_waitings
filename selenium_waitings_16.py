from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт передает данные в поле для ввода, дожидается загрузки и исчезновения элемента, затем возвращает
# значение нужного элемента

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.7.2/index.html')
    browser.find_element(By.CLASS_NAME, 'search-box').send_keys('Москва, ул. Юных Ленинцев, 60')
    browser.find_element(By.ID, 'search-button').click()
    old_result_ = (By.ID, 'old-result')
    WebDriverWait(browser, 50).until(EC.visibility_of_element_located(old_result_))
    old_result = browser.find_element(By.ID, 'old-result')
    WebDriverWait(browser, 50).until(EC.staleness_of(old_result))
    WebDriverWait(browser, 50).until(EC.element_to_be_clickable((By.ID, 'secret-button'))).click()
    print(browser.find_element(By.ID, 'result').text)
