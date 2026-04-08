import time
from appium.webdriver.common.appiumby import AppiumBy

class FilterElements:
    def __init__(self,driver):
        self.driver=driver
        self.filterBtn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[3]'
        self.wheelers2='//android.widget.TextView[@text="2 Wheelers"]'
        self.wheelers3='//android.widget.TextView[@text="3 Wheelers"]'
        self.wheelers4='//android.widget.TextView[@text="4 Wheelers"]'
        self.cvwheels='//android.widget.TextView[@text="CV (Commercial Vehicle)"]'
        self.FE='//android.widget.TextView[@text="FE (Farm Equipments)"]'
        self.CE='//android.widget.TextView[@text="CE (Construction Equipments)"]'
        self.apply_filter='//android.widget.TextView[@text="Apply Filter"]'
        self.clear_filter='//android.widget.TextView[@text="Clear"]'
        self.clear_symbol='//android.widget.ImageView'
        self.filterBtn1='//android.view.ViewGroup[@content-desc="6"]'

    def Apply_all_filters(self):
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn).click()
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.wheelers2).click()
        self.driver.find_element(AppiumBy.XPATH, self.wheelers3).click()
        self.driver.find_element(AppiumBy.XPATH, self.wheelers4).click()
        self.driver.find_element(AppiumBy.XPATH, self.cvwheels).click()
        self.driver.find_element(AppiumBy.XPATH, self.FE).click()
        self.driver.find_element(AppiumBy.XPATH, self.CE).click()
        self.driver.find_element(AppiumBy.XPATH, self.apply_filter).click()
        time.sleep(5)

    def Clear_all_filters(self):
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn1).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.clear_filter).click()
        time.sleep(3)

    def Apply_one_filter_and_clear(self):
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.wheelers3).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.apply_filter).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.clear_filter).click()
        time.sleep(3)

    def default_apply_filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.apply_filter).click()
        time.sleep(5)

    def default_clear_filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.clear_filter).click()
        time.sleep(5)

    def close_filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.clear_symbol).click()
        time.sleep(3)

    def apply_close_filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filterBtn).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.wheelers4).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.clear_symbol).click()

