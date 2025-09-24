from time import sleep

from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from webdriver_manager.chrome import ChromeDriverManager

service = Service(executable_path=ChromeDriverManager().install())


driver = Chrome(service=service)

driver.get('http://localhost:5173/')


sleep(1)

input_field = driver.find_element(By.ID, 'username')


input_field.send_keys('HOHO')

sleep(2)

input_field.send_keys(Keys.CONTROL + 'a')

sleep(2)

input_field.send_keys(Keys.BACKSPACE)

sleep(2)

