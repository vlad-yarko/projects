from time import sleep

from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager

service = Service(executable_path=ChromeDriverManager().install())


driver = Chrome(service=service)

driver.get('http://localhost:5173/')

driver.save_screenshot('screenshot.png')

