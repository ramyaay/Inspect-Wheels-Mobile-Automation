import pytest
from appium import webdriver
from appium.options.common import AppiumOptions
import time
from PageObjects.Image import image_screen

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
class TestImageFlow:

    def test_image_retake_delete_and_save(self, driver):
        page = image_screen(driver)

        page.img_retake()
        page.img_delete()
        page.scroll_to_bottom()
        page.save_con()