from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

link = "http://suninjuly.github.io/redirect_accept.html"

try:
    options = webdriver.ChromeOptions()
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--ignore-ssl-errors')
    options.add_argument('--incognito')
    
    browser = webdriver.Chrome(options=options)
    browser.get(link)

    # 1. Нажимаем на кнопку, которая открывает новую вкладку
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # 2. Получаем список всех открытых вкладок (окон)
    window_handles = browser.window_handles
    
    # 3. Переключаемся на последнюю открытую вкладку
    # window_handles[-1] означает "взять последний элемент из списка"
    new_window = window_handles[-1]
    browser.switch_to.window(new_window)

    # 4. Решаем капчу на новой странице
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