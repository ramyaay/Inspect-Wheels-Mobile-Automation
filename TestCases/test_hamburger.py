import pytest
from appium import webdriver
from appium.options.common import AppiumOptions
import time
from PageObjects.hamburger import HamburgerElements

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
class TestHamburger:

    def test_home_navigation(self, driver):
        page = HamburgerElements(driver)
        page.Hamburger_elements()
        page.Home()

    def test_support_flow(self, driver):
        page = HamburgerElements(driver)
        page.Hamburger_elements()
        page.Support()

    def test_faq_navigation(self, driver):
        page = HamburgerElements(driver)
        page.FAQ()

    def test_profile_flow(self, driver):
        page = HamburgerElements(driver)
        page.Profile()

    def test_completed_leads(self, driver):
        page = HamburgerElements(driver)
        page.Completed_leads()

    def test_date_filter(self, driver):
        page = HamburgerElements(driver)
        page.Apply_Date_Filter()

    def test_month_filter(self, driver):
        page = HamburgerElements(driver)
        page.Apply_Month_Filter()

    def test_year_filter(self, driver):
        page = HamburgerElements(driver)
        page.Apply_Year_Filter()

    def test_category_filter(self, driver):
        page = HamburgerElements(driver)
        page.Apply_Category_Filter()

    def test_all_filters_and_clear(self, driver):
        page = HamburgerElements(driver)
        page.Apply_all_Filters_and_clear()

    def test_filter_error_message(self, driver):
        page = HamburgerElements(driver)
        page.ApplyFilter_get_ErrorMsg()

    def test_search_valid_data(self, driver):
        page = HamburgerElements(driver)
        page.Search_Valid_Data()

    def test_search_invalid_data(self, driver):
        page = HamburgerElements(driver)
        page.Search_Invalid_Data()

    def test_privacy_policy(self, driver):
        page = HamburgerElements(driver)
        page.privacy_policy()
        page.scroll_to_bottom1()
        page.scroll_to_top1()
        page.back_btn_PP()

    def test_terms_and_conditions(self, driver):
        page = HamburgerElements(driver)
        page.terms_condition()
        page.scroll_to_bottom()
        page.scroll_to_top()
        page.back_btn_TC()
