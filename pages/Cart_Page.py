from datetime import time

import self
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from conftest import driver
from pages.base_page import BasePage


class Shop_Page(BasePage):

  def __init__(self, driver, timeout: int = 10):
        # IMPORTANT: call BasePage constructor so self.wait is created
        super().__init__(driver, timeout=timeout)

  Checkout_Page = (By.XPATH, "//a[@class='nav-link btn btn-primary']")


  def add_to_cart(self,name):

    products = self.driver.find_elements(By.XPATH, "//div[@class='card h-100']")

    for product in products:
     productName = product.find_element(By.XPATH, "div/h4/a").text
     print(productName)

     if productName == name:
            product.find_element(By.XPATH, "div/button").click()

  def checkout(self):
      self.click(self.Checkout_Page)





