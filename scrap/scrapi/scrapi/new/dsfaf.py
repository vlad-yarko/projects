from selenium.webdriver import Chrome
from time import sleep


driver = Chrome()
driver.get('https://x.com/home')

sleep(3000)


driver.quit()

