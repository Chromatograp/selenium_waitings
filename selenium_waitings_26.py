from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт нажимает кнопки рядом с чекбоксами в момент их активации, и забирает значение из определенного блока

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/5.9/7/index.html')
    containers = browser.find_elements(By.CLASS_NAME, 'container')
    for i in containers:
        checkbox = i.find_element(By.CSS_SELECTOR, '[type="checkbox"]')
        WebDriverWait(browser, 50).until(EC.element_to_be_selected(checkbox))
        i.find_element(By.TAG_NAME, 'button').click()
    print(browser.find_element(By.ID, 'result').text)
