
from selenium.webdriver.common.by import By


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    userid = (By.NAME, "uid")
    password = (By.NAME, "password")
    login_button = (By.NAME, "btnLogin")
    reset_button = (By.NAME, "btnReset")

    # Enter User ID
    def enter_userid(self, user_id):
        self.driver.find_element(*self.userid).send_keys(user_id)

    # Enter Password
    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    # Click Login
    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    # Click Reset
    def click_reset(self):
        self.driver.find_element(*self.reset_button).click()

    def is_userid_displayed(self):
        return self.driver.find_element(*self.userid).is_displayed()

    def is_password_displayed(self):
        return self.driver.find_element(*self.password).is_displayed()

    def is_login_button_displayed(self):
        return self.driver.find_element(*self.login_button).is_displayed()

    def is_reset_button_displayed(self):
        return self.driver.find_element(*self.reset_button).is_displayed()
