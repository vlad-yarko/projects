from selenium.webdriver.common.keys import Keys
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from bs4 import BeautifulSoup

from time import sleep


def main():
    USERNAME = 'MFastapi61539'
    CLASS_NAME = "r-30o5oe"
    EMAIL = 'myfastapi3@gmail.com'
    PASSWORD = "ddd09rAzA"

    driver = Chrome()
    driver.get('https://x.com/i/flow/login?lang=en')

    email_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, CLASS_NAME))
    )
    email_field.send_keys(EMAIL)
    email_field.send_keys(Keys.RETURN)

    username_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, CLASS_NAME))
    )
    username_field.send_keys(USERNAME)
    username_field.send_keys(Keys.RETURN)

    password_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "password"))
    )
    password_field.send_keys('ddd09rAzA')
    password_field.send_keys(Keys.RETURN)
    sleep(2)

    driver.get('https://x.com/KANYEWEST')
    while True:

        button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="empty_state_button_text"]'))
        )
        button.click()
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="tweet"]'))
        )
        soup = BeautifulSoup(driver.page_source, 'lxml')
        tweet = soup.find('article', class_="css-175oi2r r-18u37iz r-1udh08x r-1c4vpko r-1c7gwzm r-o7ynqc r-6416eg r-1ny4l3l r-1loqt21")
        tweet_text = tweet.find(
            'div',
            {
                'dir': 'auto',
                'lang': 'en',
                'class': 'css-146c3p1 r-8akbws r-krxsd3 r-dnmrzs r-1udh08x r-1udbk01 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41 r-bnwqim',
                'data-testid': 'tweetText'
            }
        ).find('span', class_="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3").text
        print(tweet_text)

        driver.refresh()


main()
# <button role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-k200y r-1j93nrh r-1mnahxq r-19yznuf r-64el8z r-1fkl15p r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" data-testid="empty_state_button_text" type="button" style="background-color: rgb(29, 155, 240); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-1777fci" style="color: rgb(255, 255, 255);"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1inkyih r-rjixqe"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">Yes, view profile</span></span></div></button>
