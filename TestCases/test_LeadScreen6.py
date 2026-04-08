import pytest
from appium import webdriver
from appium.options.common import AppiumOptions
import time
from PageObjects.LeadScreen6 import my_Lead_Screen6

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
class TestValuation:

    def test_valuate_step1(self, driver):
        valuation = my_Lead_Screen6(driver)
        valuation.Valuate_Step1()
        valuation.scroll_to_bottom1()
        valuation.valuate_step2()
        valuation.scroll_to_bottom2()
        valuation.valuate_step3()
        valuation.scroll_to_bottom3()
        valuation.valuate_step4()
        valuation.scroll_to_bottom4()
        valuation.valuate_step5()
        valuation.scroll_to_bottom5()
        valuation.valuate_step6()
        valuation.Step1_save()

    def test_valuate_step2(self, driver):
        valuation = my_Lead_Screen6(driver)
        valuation.Step2_valuate()
        valuation.scroll_to_bottom6()
        valuation.Step2_valuate1()
        valuation.scroll_to_bottom7()
        valuation.Step2_valuate2()

    def test_valuate_step3(self, driver):
        valuation = my_Lead_Screen6(driver)

        valuation.Step3_valuate()
        valuation.scroll_to_bottom8()
        valuation.Step3_valuate1()

        valuation.scroll_to_bottom9()
        valuation.Step3_valuate2()

        valuation.scroll_to_bottom10()
        valuation.Step3_valuate3()

        valuation.scroll_to_bottom11()
        valuation.Step3_valuate4()

        valuation.scroll_to_bottom12()
        valuation.Step3_valuate5()

        valuation.scroll_to_bottom13()
        valuation.Step3_valuate6()

        valuation.scroll_to_bottom14()
        valuation.Step3_valuate7()

        valuation.scroll_to_bottom15()
        valuation.Step3_valuate8()

        valuation.scroll_to_bottom16()
        valuation.Step3_valuate9()

        valuation.scroll_to_bottom17()
        valuation.Step3_valuate10()

        valuation.scroll_to_bottom18()
        valuation.Step3_valuate11()
