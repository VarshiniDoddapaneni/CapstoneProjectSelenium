
import pytest
import os
from dotenv import load_dotenv
from selenium import webdriver
load_dotenv()
@pytest.fixture
def driver():

    browser = os.getenv("BROWSER").lower()

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError("Unsupported browser")

    driver.maximize_window()

    yield driver

    driver.quit()
