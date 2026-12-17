
from selenium.webdriver.common.by import By


class ManagerPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    manager_link = (By.LINK_TEXT, "Manager")
    new_customer_link = (By.LINK_TEXT, "New Customer")

    # Check Manager link
    def is_manager_link_displayed(self):
        return self.driver.find_element(*self.manager_link).is_displayed()

    # Check New Customer link
    def is_new_customer_link_displayed(self):
        return self.driver.find_element(*self.new_customer_link).is_displayed()
