import time

import pytest

from pages.login_page import PracticeLoginPage
from helpers.highlight_helper import Highlighter
from helpers.screenshot_helper import save_full_screenshot

BASE_URL = "https://www.rahulshettyacademy.com/loginpagePractise/"


def test_submit_form_success(driver):
    driver.get(BASE_URL)
    # inject highlight JS for visual debugging (optional)
    Highlighter.inject_highlight_js(driver)

    page = PracticeLoginPage(driver)
    page.login("rahulshettyacademy", "learning")
    page.set_checkbox(check=True)
    page.go_next()
    page.choose_category2()
    page.fill_profile("sourabh", "sourabhshrivastava569@gmail.com", gender="Female", date="1990-10-09")
    page.submit()

    # small wait to let click highlight render (for screenshots)
    time.sleep(0.12)

    success_text = page.get_success_text()
    assert "submitted successfully" in success_text.lower(), f"Unexpected success: {success_text}"

    # save success screenshot
    path = save_full_screenshot(driver, prefix='success')
    print('Saved screenshot:', path)
