from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import re

# Скрипт собирает элементы со страниц с определенным URL, затем вычисляет сумму числовых элементов и проверяет ее на том же сайте

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/9/9.4.2/index.html')
    pattern = r'^https://parsinger\.ru/selenium/9/9\.4\.2/ok/ok_\d+\.html$'
    browser.find_element(By.CLASS_NAME, 'button-text').click()
    numbers = set()
    while True:
        try:
            if "index_2" in browser.current_url:
                print('Все!')
                sum_numbers = sum(numbers)
                print(sum_numbers)
                browser.find_element(By.ID, 'sumInput').send_keys(sum_numbers)
                browser.find_element(By.ID, 'checkButton').click()
                print(browser.find_element(By.ID, 'result').text)
                break
            elif re.match(pattern, browser.current_url):
                number_element = WebDriverWait(browser, 5).until(EC.presence_of_element_located((By.CLASS_NAME, "number")))
                numbers.add(int(number_element.text))
            else:
                print('Страница не подходит, число не будет учтено')
        except Exception as e:
            print('Произошла ошибка')

