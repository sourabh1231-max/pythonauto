from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class PracticeLoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    SIGNIN_BTN = (By.ID, "signInBtn")
    CATEGORY2 = (By.XPATH, "//*[text()='Category 2']")
    NAME_INPUT = (By.XPATH, "(//*[@name='name'])[1]")
    EMAIL_INPUT = (By.NAME, "email")
    GENDER_SELECT = (By.ID, "exampleFormControlSelect1")
    FORM_SUBMIT = (By.XPATH, "//input[@type='submit']")
    ALERT_SUCCESS = (By.CSS_SELECTOR, ".alert.alert-success.alert-dismissible")
    DATE_INPUT = (By.XPATH, "//input[@type='date']")
    RADIO_STUDENT_LABEL = (By.XPATH, "//label[@for='inlineRadio1']")


    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)

    def set_checkbox(self, check=True):
        el = self.find(self.CHECKBOX)
        if check != el.is_selected():
            self.click(self.CHECKBOX)

    def go_next(self):
        self.click(self.SIGNIN_BTN)

    def choose_category2(self):
        self.click(self.CATEGORY2)

    def fill_profile(self, name, email, gender="Female", date="1990-10-09"):
        self.type(self.NAME_INPUT, name)
        self.type(self.EMAIL_INPUT, email)
        select = Select(self.find(self.GENDER_SELECT))
        select.select_by_visible_text(gender)
        self.type(self.DATE_INPUT, date)

    def submit(self):
        self.click(self.FORM_SUBMIT)

    def get_success_text(self):
        return self.get_text(self.ALERT_SUCCESS)




