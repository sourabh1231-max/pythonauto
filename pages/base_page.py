from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, by_locator):
        return self.wait.until(EC.presence_of_element_located(by_locator))

    def click(self, by_locator):
        el = self.wait.until(EC.element_to_be_clickable(by_locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        self.driver.execute_script("arguments[0].click();", el)
        return el

    def type(self, by_locator, text):
        el = self.wait.until(EC.visibility_of_element_located(by_locator))
        el.clear()
        el.send_keys(text)
        return el

    def get_text(self, by_locator):
        el = self.wait.until(EC.visibility_of_element_located(by_locator))
        return el.text.strip()

    def clear(self, by_locator, text):
        el = self.wait.until(EC.visibility_of_element_located(by_locator))
        el.clear()

    def get_value(self, locator, timeout=10):
        return self.find(locator).get_attribute("value")