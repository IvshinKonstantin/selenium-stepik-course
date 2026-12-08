from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

link = "http://suninjuly.github.io/explicit_wait2.html"

try:
    options = webdriver.ChromeOptions()
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--incognito')
    
    browser = webdriver.Chrome(options=options)
    browser.get(link)

    # 1. Ждем, пока цена не станет "$100" (максимум 12 секунд)
    # Находим элемент с id="price" и ждем, пока в нем появится текст "$100"
    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )

    # 2. Нажимаем на кнопку Book (теперь она активна)
    book_button = browser.find_element(By.ID, "book")
    book_button.click()

    # 3. Решаем капчу на новой странице
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    y = calc(x)
    
    input_answer = browser.find_element(By.ID, "answer")
    input_answer.send_keys(y)
    
    # 4. Нажимаем кнопку Submit
    submit_button = browser.find_element(By.ID, "solve")
    submit_button.click()

finally:
    time.sleep(10)
    browser.quit()