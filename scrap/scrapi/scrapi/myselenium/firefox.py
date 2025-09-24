from time import sleep

from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service

from webdriver_manager.firefox import GeckoDriverManager

service = Service(executable_path=GeckoDriverManager().install())

driver = Firefox(service=service)

sleep(5)
