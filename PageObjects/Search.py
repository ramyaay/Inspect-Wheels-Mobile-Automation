import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver import Keys


class search_Elements:
    def __init__(self,driver):
        self.driver = driver
        self.searchbar='//android.widget.EditText[@text="Search..."]'
        self.search_icon='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]'
        self.search_bar1='//android.widget.EditText[@text="Mysuru"]'
        self.search_bar2='//android.widget.EditText[@text="4567"]'
        self.searchbar2='//android.widget.EditText[@text="Search..."]'
        self.search_icon2='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]'
    def search_location(self):
        self.driver.find_element(AppiumBy.XPATH, self.searchbar).send_keys("Mysuru")
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.search_icon).click()

    def search_regno(self):
        search = self.driver.find_element(AppiumBy.XPATH, self.search_bar1)
        search.click()
        time.sleep(0.5)
        search.send_keys(Keys.DELETE)
        self.driver.press_keycode(67)
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.searchbar2).send_keys("4567")
        self.driver.press_keycode(66)

    def search_LeadID(self):
        search = self.driver.find_element(AppiumBy.XPATH, self.search_bar2)
        search.click()
        time.sleep(0.5)
        search.send_keys(Keys.DELETE)
        self.driver.press_keycode(67)
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.searchbar2).send_keys("CVRPO0000172")
        self.driver.press_keycode(66)

