from playwright.sync_api import sync_playwright


def fetch_data() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) # headless=True
        page = browser.new_page()
        page.goto("https://www.olx.ua/uk/")
        browser.close()
        
        
fetch_data()
