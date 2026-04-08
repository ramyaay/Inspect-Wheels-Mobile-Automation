import pytest
from appium import webdriver
from appium.options.common import AppiumOptions
import time
from PageObjects.LeadScreen5 import my_Lead_Screen5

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
class TestValuationSteps:

    def test_valuate_now(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.valuate_now()

    def test_step1_part1(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step1_valuate1()

    def test_scroll(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom()

    def test_step1_part2(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step1_valuate2()

    def test_scroll_1(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom1()

    def test_step1_part3(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step1_valuate3()

    def test_scroll_2(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom2()

    def test_step1_part4(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step1_valuate4()

    def test_scroll_3(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom3()

    def test_step1_part5(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step1_valuate5()

    def test_scroll_4(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom4()

    def test_step1_save(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step1_valuate6()

    def test_step2_part1(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step2_valuate1()

    def test_scroll_5(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom5()

    def test_step2_part2(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step2_valuate2()

    def test_scroll_6(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom6()

    def test_step2_part3(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step2_valuate3()

    def test_scroll_7(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom7()

    def test_step2_part4(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step2_valuate4()

    def test_step3_part1(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate1()

    def test_scroll_8(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom8()

    def test_step3_part2(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate2()

    def test_scroll_9(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom9()

    def test_step3_part3(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate3()

    def test_scroll_10(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom10()

    def test_step3_part4(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate4()

    def test_scroll_11(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom11()

    def test_step3_part5(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate5()

    def test_scroll_12(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom12()

    def test_step3_part6(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate6()

    def test_scroll_13(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom13()

    def test_step3_part7(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate7()

    def test_scroll_14(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom14()

    def test_step3_part8(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate8()

    def test_scroll_15(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom15()

    def test_step3_part9(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate9()

    def test_scroll_16(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom16()

    def test_step3_part10(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate10()

    def test_scroll_17(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom17()

    def test_step3_part11(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate11()

    def test_scroll_18(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.scroll_to_bottom18()

    def test_step3_part12(self, driver):
        valuation = my_Lead_Screen5(driver)
        valuation.Step3_valuate12()


