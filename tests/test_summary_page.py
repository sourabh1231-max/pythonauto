import time

import self
from selenium.webdriver.common.by import By

from pages.Cart_Page import Shop_Page
from pages.login_page import PracticeLoginPage
from helpers.highlight_helper import Highlighter
from helpers.screenshot_helper import save_full_screenshot
from pages.summary_page import summary_page

BASE_URL = "https://www.rahulshettyacademy.com/loginpagePractise/"

def test_add_to_cart(driver, name, qty, price):
    driver.get(BASE_URL)
    # inject highlight JS for visual debugging (optional)
    Highlighter.inject_highlight_js(driver)

    page = PracticeLoginPage(driver)
    page.login("rahulshettyacademy", "learning")
    page.set_checkbox(check=True)
    page.go_next()
    save_full_screenshot(driver, prefix='LoginPage')
    time.sleep(5)
    shop= Shop_Page(driver)
    shop.add_to_cart(name)
    save_full_screenshot(driver, prefix='Cart_Page')
    Highlighter.inject_highlight_js(driver)
    time.sleep(5)
    Highlighter.inject_highlight_js(driver)
    shop.checkout()
    time.sleep(5)
    summary=summary_page(driver)
    Sel=summary.product_selection()
    print('Product Selection:', Sel)
    assert Sel in summary.product_selection()==name
    quan=summary.quantity_selection()
    print('Quantity Selection:',quan)
    assert quan in summary.quantity_selection()=="1"
    pur_text = summary.per_unit_cost(price)  # pass price here
    assert pur_text.strip() == f"₹. {price}"
    print('Purchase Price:', pur_text)
    save_full_screenshot(driver, prefix='summary page')
    summary.checkout()
    time.sleep(1)















