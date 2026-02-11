from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт закрывает рекламный баннер на странице и нажимает на кнопку под ним

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/5.9/4/index.html')
    WebDriverWait(browser, 50).until(EC.visibility_of_element_located((By.ID, 'closeBtn'))).click()
    WebDriverWait(browser, 50).until(EC.invisibility_of_element_located((By.ID, 'ad')))
    browser.find_element(By.TAG_NAME, 'button').click()
    print(browser.find_element(By.ID, 'message').text)
