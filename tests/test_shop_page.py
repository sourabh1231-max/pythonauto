import time

import self
from selenium.webdriver.common.by import By

from pages.Cart_Page import Shop_Page
from pages.login_page import PracticeLoginPage
from helpers.highlight_helper import Highlighter
from helpers.screenshot_helper import save_full_screenshot

BASE_URL = "https://www.rahulshettyacademy.com/loginpagePractise/"

def test_add_to_cart(driver):
    driver.get(BASE_URL)
    # inject highlight JS for visual debugging (optional)
    Highlighter.inject_highlight_js(driver)

    page = PracticeLoginPage(driver)
    page.login("rahulshettyacademy", "learning")
    page.set_checkbox(check=True)
    page.go_next()
    time.sleep(5)
    shop= Shop_Page(driver)
    shop.add_to_cart()
    Highlighter.inject_highlight_js(driver)
    time.sleep(5)
    Highlighter.inject_highlight_js(driver)
    shop.checkout()
    time.sleep(5)
# save success screenshot
    path = save_full_screenshot(driver, prefix='success')
    print('Saved screenshot:', path)




