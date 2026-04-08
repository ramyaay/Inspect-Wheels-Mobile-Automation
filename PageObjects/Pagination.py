import time
from appium.webdriver.common.appiumby import AppiumBy

class pagination_Ele:
    def __init__(self,driver):
        self.driver=driver
        self.NxtBtn='//android.widget.TextView[@text="Next ▶"]'
        self.PrevBtn='//android.widget.TextView[@text="◀ Prev"]'
        self.PageDrop_Down='//android.view.ViewGroup[@content-desc="5"]/android.view.ViewGroup/android.widget.ImageView'

    def Nxt_Page(self):
        self.driver.find_element(AppiumBy.XPATH,self.NxtBtn).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.NxtBtn).click()
        self.driver.find_element(AppiumBy.XPATH, self.NxtBtn).click()

    def Prev_Page(self):
        self.driver.find_element(AppiumBy.XPATH, self.PrevBtn).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.PrevBtn).click()
        self.driver.find_element(AppiumBy.XPATH, self.PrevBtn).click()

    def Drop_Down_Page(self):
        self.driver.find_element(AppiumBy.XPATH, self.PageDrop_Down).click()





