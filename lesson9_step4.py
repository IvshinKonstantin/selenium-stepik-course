from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

link = "http://suninjuly.github.io/alert_accept.html"

try:
    options = webdriver.ChromeOptions()
    # Отключаем предупреждения безопасности
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--ignore-ssl-errors')
    options.add_argument('--allow-insecure-localhost')
    # Запускаем в режиме инкогнито (часто помогает обойти этот баннер)
    options.add_argument('--incognito')
    
    browser = webdriver.Chrome(options=options)
    browser.get(link)

    # 1. Нажимаем на кнопку
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # 2. Переключаемся на alert и принимаем его
    alert = browser.switch_to.alert
    alert.accept()

    # 3. На новой странице решаем капчу
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    y = calc(x)
    
    input_answer = browser.find_element(By.ID, "answer")
    input_answer.send_keys(y)
    
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    time.sleep(10)
    browser.quit()