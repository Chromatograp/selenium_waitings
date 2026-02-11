from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт нажимает кнопку в тот момент, когда чекбокс активируется, и забирает текст из блока

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/5.9/6/index.html')
    WebDriverWait(browser, 50).until(EC.element_located_to_be_selected((By.ID, 'myCheckbox')))
    browser.find_element(By.TAG_NAME, 'button').click()
    print(browser.find_element(By.ID, 'result').text)