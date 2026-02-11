from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт собирает текст из различных блоков страницы и закрывает рекламные окна, всплывающие по мере сбора информации

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/5.9/5/index.html')
    close_button = browser.find_element(By.TAG_NAME, 'button')
    if close_button.is_displayed():
        close_button.click()
    password = []
    for i in range(9):
        WebDriverWait(browser, 50).until(EC.invisibility_of_element_located((By.ID, 'ad_window')))
        WebDriverWait(browser, 60).until(EC.element_to_be_clickable((By.CSS_SELECTOR, f'[data-index="{i}"]'))).click()
        WebDriverWait(browser, 60).until(EC.element_to_be_clickable((By.TAG_NAME, 'button'))).click()
        WebDriverWait(browser, 50).until(EC.invisibility_of_element_located((By.ID, 'ad_window')))
        box = browser.find_element(By.CSS_SELECTOR, f'[data-index="{i}"]')
        puzzle = WebDriverWait(browser, 10).until(lambda _: box.text != '')
        password.append(box.text)
    print('-'.join(password))