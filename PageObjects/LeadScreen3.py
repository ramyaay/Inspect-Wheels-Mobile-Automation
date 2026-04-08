import time
from appium.webdriver.common.appiumby import AppiumBy

class my_Lead_Screen3:
    def __init__(self,driver):
        self.driver = driver
        self.valuate_btn='(//android.view.ViewGroup[@content-desc="Valuate Now"])[1]'
        self.video='//android.widget.TextView[@text="Click here to upload video"]'
        self.vid_btn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[4]'
        self.image1='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[4]/android.view.ViewGroup/android.widget.ImageView'
        self.img_btn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[2]'
        self.image2='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[7]/android.view.ViewGroup/android.widget.ImageView'
        self.image3='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.image4='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[13]/android.view.ViewGroup/android.widget.ImageView'
        self.image5='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[3]/android.view.ViewGroup/android.widget.ImageView'
        self.image6='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[6]/android.view.ViewGroup/android.widget.ImageView'
        self.image7='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[9]/android.view.ViewGroup/android.widget.ImageView'
        self.image8='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[12]/android.view.ViewGroup/android.widget.ImageView'
        self.image9='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup/android.widget.ImageView'
        self.image10='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[4]/android.view.ViewGroup/android.widget.ImageView'
        self.image11='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[7]/android.view.ViewGroup/android.widget.ImageView'
        self.image12='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.image13='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[13]/android.view.ViewGroup/android.widget.ImageView'
        self.image14='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[16]/android.view.ViewGroup/android.widget.ImageView'
        self.image15='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[7]/android.view.ViewGroup/android.widget.ImageView'
        self.image16='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.image17='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[13]/android.view.ViewGroup/android.widget.ImageView'
        self.image18='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.Step1_save='Save And Continue'
        self.veh_type='CE'
        self.location='//android.widget.EditText[@text="Search for a Location"]'
        self.set_location='//android.widget.TextView[@text="Mysore Palace, Agrahara, Chamrajpura, Mysuru, Karnataka, India"]'
        self.cabin='Open'
        self.Hours_used='//android.widget.EditText[@text="Enter Hours Used"]'
        self.fuel_type='Diesel'
        self.veh_reg_no='//android.widget.EditText[@text="Enter Vehicle Registration Number"]'
        self.chassiss_no='//android.widget.EditText[@text="Enter Chassis Number"]'
        self.Engine_no='//android.widget.EditText[@text="Enter Engine Number"]'
        self.accident='No'
        self.Major_issue='ENGINE BROKEN / NOT AVAILABLE'
        self.veh_inspection_loc='RTO'
        self.veh_summary='//android.widget.EditText[@text="Enter Vehicle Summary"]'
        self.Step2_save='Save And Continue'
        self.keys='Available'
        self.battery='Satisfactory'
        self.Mechanical_cond='(//android.view.ViewGroup[@content-desc="Average"])[1]'
        self.body_frame='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.starts='Yes'
        self.Num_of_tyres='//android.widget.EditText[@text="Enter Number of Tyres/Tracks"]'
        self.Engine_cond='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.Machine_operation='(//android.view.ViewGroup[@content-desc="Yes"])[1]'
        self.current_veh_cond='Breakdown'
        self.RC_status='Duplicate'
        self.insurence='Third Party'
        self.hypothecation='(//android.view.ViewGroup[@content-desc="No"])[2]'
        self.hpa_bank='Cholamandalam Investment And Finance Company'
        self.tyre1='(//android.view.ViewGroup[@content-desc="0%"])[1]'
        self.tyre2='(//android.view.ViewGroup[@content-desc="25%"])[2]'
        self.tyre3='(//android.view.ViewGroup[@content-desc="50%"])[3]'
        self.tyre4='(//android.view.ViewGroup[@content-desc="75%"])[4]'
        self.tyre5='(//android.view.ViewGroup[@content-desc="90%"])[5]'
        self.tyre6='(//android.view.ViewGroup[@content-desc="75%"])[6]'
        self.tyre7='(//android.view.ViewGroup[@content-desc="50%"])[7]'
        self.tyre8='(//android.view.ViewGroup[@content-desc="25%"])[8]'
        self.Step3_submit='Submit'
        self.complete_valuate_msg = '//android.widget.TextView[@resource-id="toastText2"]'

    def valuate_now(self):
        self.driver.find_element(AppiumBy.XPATH, self.valuate_btn).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.video).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.vid_btn).click()

    def Step1_valuate1(self):
        self.driver.find_element(AppiumBy.XPATH, self.image1).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image2).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image3).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image4).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)

    def scroll_to_bottom(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.image5).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image6).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image7).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image8).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)

    def scroll_to_bottom1(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.image9).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image10).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image11).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image12).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image13).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image14).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)

    def scroll_to_bottom2(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.image15).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image16).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image17).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)

    def scroll_to_bottom3(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate5(self):
        self.driver.find_element(AppiumBy.XPATH, self.image18).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)

    def scroll_to_bottom4(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate6(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step1_save).click()

    def Step2_valuate(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_type).click()
        time.sleep(1)
        search_box=self.driver.find_element(AppiumBy.XPATH, self.location).send_keys("Mysore")
        time.sleep(1)
        search_box.click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.set_location).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.cabin).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Hours_used).send_keys("24")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.fuel_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_reg_no).send_keys("5678")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.chassiss_no).send_keys("WVWZZZ1JZXW000123")

    def scroll_to_bottom5(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate1(self):
        self.driver.find_element(AppiumBy.XPATH, self.Engine_no).send_keys("G4FCU123456")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.accident).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Major_issue).click()
        time.sleep(1)

    def scroll_to_bottom6(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate2(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_inspection_loc).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_summary).send_keys("Vehicles play a crucial role in daily life, business operations, and logistics, enabling mobility, trade, and economic growth.")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step2_save).click()
        time.sleep(1)

    def scroll_to_bottom7(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.keys).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.battery).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Mechanical_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.body_frame).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.starts).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Num_of_tyres).send_keys("8")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_cond).click()
        time.sleep(1)

    def scroll_to_bottom8(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.Machine_operation).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.current_veh_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.RC_status).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.insurence).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.hypothecation).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.hpa_bank).click()
        time.sleep(1)

    def scroll_to_bottom9(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def scroll_to_bottom10(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.tyre1).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre2).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre3).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre4).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre5).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre6).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre7).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre8).click()
        time.sleep(1)

    def scroll_to_bottom11(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate4(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step3_submit).click()
        time.sleep(3)
        try:
            completed_msg = self.driver.find_element(AppiumBy.XPATH, self.complete_valuate_msg).text

            print("Completed Message:", completed_msg)
            if "completed" in completed_msg:
                print("vehicle valuate sucessfully")
            else:
                print("Incorrect message displayed")

        except Exception as e:
            print("completed message not displayed")
            print("Exception:", e)
            assert False, "completed message missing"




