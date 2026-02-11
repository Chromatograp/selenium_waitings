from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления текста в поле ввода, а затем дожидается появления текста в целевом элементе
# и возвращает его

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.6.2/index.html')
    browser.find_element(By.ID, 'ask-jaskier').click()
    locator = (By.ID, 'recipe_field')
    password = (By.ID, 'password')
    WebDriverWait(browser, 50).until(EC.text_to_be_present_in_element_value(locator, "Селениумий"))
    WebDriverWait(browser, 50).until(EC.visibility_of_element_located(password))
    print(browser.find_element(By.ID, 'password').text)