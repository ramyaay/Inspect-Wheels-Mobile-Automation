import time
from appium.webdriver.common.appiumby import AppiumBy

class image_screen:
    def __init__(self,driver):
        self.driver = driver
        self.valuate_btn='(//android.view.ViewGroup[@content-desc="Valuate Now"])[1]'
        self.image1 = '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[4]/android.view.ViewGroup/android.widget.ImageView'
        self.img_btn = '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[2]'
        self.retake='Retake'
        self.delete='Delete'
        self.error_msg = '//android.widget.TextView[@resource-id="android:id/message"]'
        self.save_btn='Save And Continue'
        self.ok_btn='//android.widget.Button[@resource-id="android:id/button1"]'

    def img_retake(self):
        self.driver.find_element(AppiumBy.XPATH, self.valuate_btn).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.image1).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image1).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.retake).click()
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)

    def img_delete(self):
        self.driver.find_element(AppiumBy.XPATH, self.image1).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.delete).click()
        time.sleep(2)

    def scroll_to_bottom(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(6)')
        time.sleep(2)

    def save_con(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.save_btn).click()
        time.sleep(1)
        try:
            step1_error_msg = self.driver.find_element(AppiumBy.XPATH, self.error_msg).text

            print("Error Message:", step1_error_msg)
            if "required" in step1_error_msg:
                print("Stage 1 required message displayed")
            else:
                print("Incorrect message displayed")

        except Exception as e:
            print("required message not displayed")
            print("Exception:", e)
            assert False, "required message missing"
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.ok_btn).click()


