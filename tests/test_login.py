from pages.manager_page import ManagerPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoAlertPresentException
from utilities.read_excel import ExcelReader
import os
from dotenv import load_dotenv
from pages.login_page import LoginPage

load_dotenv()


def test_login_page_title(driver):

    url = os.getenv("URL")
    expected_title = os.getenv("LOGIN_PAGE_TITLE")

    driver.get(url)

    actual_title = driver.title

    assert actual_title == expected_title

def test_login_page_ui(driver):

    login_page = LoginPage(driver)

    driver.get(os.getenv("URL"))

    assert login_page.is_userid_displayed()
    assert login_page.is_password_displayed()
    assert login_page.is_login_button_displayed()
    assert login_page.is_reset_button_displayed()

def test_login_with_excel_data(driver):

    login_page = LoginPage(driver)

    driver.get(os.getenv("URL"))

    user_id = ExcelReader.read_excel_data(
        "TestData.xlsx", "LoginData", 1, 2
    )

    password = ExcelReader.read_excel_data(
        "TestData.xlsx", "LoginData", 2, 2
    )

    login_page.enter_userid(user_id)
    login_page.enter_password(password)
    login_page.click_login()
    try:
        alert = driver.switch_to.alert
        print("Login alert:", alert.text)
        alert.accept()

    except NoAlertPresentException:
        print("No login alert found")

    WebDriverWait(driver, 15).until(
        EC.title_is(os.getenv("HOME_PAGE_TITLE"))
    )
    assert user_id in driver.page_source

def test_manager_home_page_title(driver):

    driver.get(os.getenv("URL"))

    login_page = LoginPage(driver)

    user_id = ExcelReader.read_excel_data(
        "TestData.xlsx", "LoginData", 1, 2
    )

    password = ExcelReader.read_excel_data(
        "TestData.xlsx", "LoginData", 2, 2
    )

    login_page.enter_userid(user_id)
    login_page.enter_password(password)
    login_page.click_login()

    WebDriverWait(driver, 15).until(
        EC.title_is(os.getenv("HOME_PAGE_TITLE"))
    )

    assert driver.title == os.getenv("HOME_PAGE_TITLE")

def test_manager_page_links(driver):

    login_page = LoginPage(driver)

    driver.get(os.getenv("URL"))

    user_id = ExcelReader.read_excel_data(
        "TestData.xlsx", "LoginData", 1, 2
    )

    password = ExcelReader.read_excel_data(
        "TestData.xlsx", "LoginData", 2, 2
    )

    login_page.enter_userid(user_id)
    login_page.enter_password(password)
    login_page.click_login()

    WebDriverWait(driver, 15).until(
        EC.title_is(os.getenv("HOME_PAGE_TITLE"))
    )

    manager_page = ManagerPage(driver)

    assert manager_page.is_manager_link_displayed()
    assert manager_page.is_new_customer_link_displayed()
