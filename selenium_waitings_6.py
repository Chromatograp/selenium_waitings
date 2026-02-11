from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается изменения URL после нажати кнопки, затем возвращает значение нужного блока

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.4.1/3VT6JyXnI7EQqG0632xSAQyD4Z.html')
    while True:
        try:
            browser.find_element(By.ID, 'searchLink').click()
            WebDriverWait(browser, 15).until(EC.url_contains("qLChv49"))
            break
        except Exception as e:
            print('Пока нет.')

    browser.find_element(By.ID, 'checkButton').click()
    print(browser.find_element(By.TAG_NAME, 'p').text)