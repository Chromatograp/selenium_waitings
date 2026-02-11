from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Скрипт дожидается появления определенных элементов на странице и передает значение из выпадающего окна

with webdriver.Chrome() as browser:
    browser.get('https://parsinger.ru/selenium/5.9/3/index.html')
    ids_to_find = ['xhkVEkgm', 'QCg2vOX7', '8KvuO5ja', 'CFoCZ3Ze', '8CiPCnNB', 'XuEMunrz', 'vmlzQ3gH', 'axhUiw2I',
                   'jolHZqD1', 'ZM6Ms3tw', '25a2X14r', 'aOSMX9tb', 'YySk7Ze3', 'QQK13iyY', 'j7kD7uIR']
    for i in ids_to_find:
        locator = (By.CSS_SELECTOR, f'div[id="{i}"]')
        element = WebDriverWait(browser, 50).until(EC.visibility_of_element_located(locator))
        if element:
            element.click()
    password = browser.switch_to.alert.text
    print(password)