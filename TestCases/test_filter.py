import pytest
from appium import webdriver
from appium.options.common import AppiumOptions
import time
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
class TestFilters:

    def test_all_filter_scenarios(self, driver):
        filters = FilterElements(driver)

        filters.Apply_all_filters()
        filters.Clear_all_filters()

        filters.Apply_one_filter_and_clear()

        filters.default_apply_filter()
        filters.default_clear_filter()

        filters.close_filter()
        filters.apply_close_filter()
