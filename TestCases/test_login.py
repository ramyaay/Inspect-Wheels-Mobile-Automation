import pytest
from appium import webdriver
from appium.options.common import AppiumOptions
import time
from selenium.common.exceptions import NoSuchElementException

from PageObjects.Image import image_screen
from PageObjects.LeadScreen import my_Lead_Screen
from PageObjects.LeadScreen1 import my_Lead_Screen1
from PageObjects.LeadScreen2 import my_Lead_Screen2
from PageObjects.LeadScreen3 import my_Lead_Screen3
from PageObjects.LeadScreen4 import my_Lead_Screen4
from PageObjects.LeadScreen5 import my_Lead_Screen5
from PageObjects.Pagination import pagination_Ele
from PageObjects.Search import search_Elements
from PageObjects.hamburger import HamburgerElements
from PageObjects.loginPage import LoginPage
from PageObjects.filter import FilterElements

@pytest.fixture(scope="function")
def driver():
    cap = {
        "platformName": "Android",
        "appium:automationName": "UiAutomator2",
        "appium:deviceName": "emulator-5554",
        "appium:platformVersion": "16",
        # "appPackage": "com.inspect_wheels",
        # "appActivity": ".MainActivity",
        "appium:ignoreHiddenApiPolicyError": True,
        "appium:disableWindowAnimation": True,
        "appium:autoGrantPermissions": True,

        "appium:uiautomator2ServerInstallTimeout": 120000,
        "appium:uiautomator2ServerLaunchTimeout": 120000,
        "appium:adbExecTimeout": 120000,

        "appium:noReset": True
    }

    driver = webdriver.Remote("http://127.0.0.1:4723",options=AppiumOptions().load_capabilities(cap))

    time.sleep(3)
    yield driver
    driver.quit()

@pytest.mark.usefixtures("driver")
class TestLogin:

    def test_valid_login(self, driver):
        login = LoginPage(driver)
        login.login()
        login.logout()

    def test_login_without_credentials(self, driver):
        login = LoginPage(driver)
        login.default_login()

    def test_invalid_username(self, driver):
        login = LoginPage(driver)
        login.invalid_username()

    def test_invalid_password(self, driver):
        login = LoginPage(driver)
        login.incorrect_password()

    def test_invalid_username_and_password(self, driver):
        login = LoginPage(driver)
        login.both_User_Password_Incorrect()

    def test_forgot_password(self, driver):
        login = LoginPage(driver)
        login.forgot_password()

    def test_password_visibility(self, driver):
        login = LoginPage(driver)
        login.password_visible()

    def test_without_username(self, driver):
        login = LoginPage(driver)
        login.without_username()

    def test_without_password(self, driver):
        login = LoginPage(driver)
        login.without_password()
