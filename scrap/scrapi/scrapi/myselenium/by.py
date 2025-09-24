from time import sleep

from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

from webdriver_manager.chrome import ChromeDriverManager

service = Service(executable_path=ChromeDriverManager().install())

URL = 'http://localhost:5173/'

driver = Chrome(service=service)
driver.get(URL)

headers = driver.find_elements(By.CSS_SELECTOR, '#root > #elements > h1')

sleep(3)

for header in headers:
    print(header.text)
    print(header.size)
    print(header.rect)
    print(header.location)

sleep(3)

button1 = driver.find_element(By.ID, 'button-click')
button1.click()

sleep(3)

button2 = driver.find_element(By.CLASS_NAME, 'active')
button2.click()
print(button2.get_attribute('class'))


input_field = driver.find_element(By.NAME, 'username')
input_field.send_keys('Vlad')
sleep(3)
input_field.clear()

sleep(3)
all_divs = driver.find_elements(By.TAG_NAME, 'div')

screenshots = ['div1.png', 'div2.png']


for ind, div in enumerate(all_divs):
    div.screenshot(screenshots[ind])

sleep(3)

link1 = driver.find_element(By.LINK_TEXT, 'Click on me asshole')
link1.click()
sleep(3)
driver.back()
sleep(3)
link2 = driver.find_element(By.PARTIAL_LINK_TEXT, 'asshole')
link2.click()
sleep(3)
driver.back()
sleep(3)

