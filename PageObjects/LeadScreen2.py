import time
from appium.webdriver.common.appiumby import AppiumBy

class my_Lead_Screen2:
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
        self.Step1_save='Save And Continue'
        self.veh_type='Scooter'
        self.location='//android.widget.EditText[@text="Search for a Location"]'
        self.color='//android.widget.EditText[@text="Enter Color"]'
        self.transmission_type='Without clutch'
        self.Odometer='//android.widget.EditText[@text="Enter Odometer Reading"]'
        self.veh_reg_no='//android.widget.EditText[@text="Enter Vehicle Registration Number"]'
        self.reg_no='//android.widget.EditText[@text="Enter Chassis Number"]'
        self.chassiss_no='//android.widget.EditText[@text="Enter Chassis Number"]'
        self.set_location='//android.widget.TextView[@text="Bangalore, Karnataka, India"]'
        self.accident='No'
        self.veh_inspection='New car showroom'
        self.veh_summary='//android.widget.EditText[@text="Enter Vehicle Summary"]'
        self.Step2_save='Save And Continue'
        self.fuel_type='Petrol'
        self.Engine_no='//android.widget.EditText[@text="Enter Engine Number"]'
        self.Engine_cc='//android.widget.EditText[@text="Enter Engine CC"]'
        self.Engine_cond='Average'
        self.fuel_tank_cond='Scratches And Dents'
        self.silencer='(//android.view.ViewGroup[@content-desc="Bad"])[2]'
        self.silencer_cover='(//android.view.ViewGroup[@content-desc="Missing"])[2]'
        self.kick_start_cond='(//android.view.ViewGroup[@content-desc="Good"])[3]'
        self.gear_shift_lever='(//android.view.ViewGroup[@content-desc="NA"])[4]'
        self.charger='No'
        self.major_issue='PARKED FOR MORE THAN 2 YEARS'
        self.front_scoop='Average'
        self.rear_shock='Normal'
        self.disc_break_front='(//android.view.ViewGroup[@content-desc="Missing"])[2]'
        self.disc_break_rear='(//android.view.ViewGroup[@content-desc="Missing"])[3]'
        self.body_type='Metal'
        self.fark_bend='(//android.view.ViewGroup[@content-desc="Yes"])[1]'
        self.tyre1='(//android.view.ViewGroup[@content-desc="50%"])[1]'
        self.tyre2='(//android.view.ViewGroup[@content-desc="50%"])[2]'
        self.battery='(//android.view.ViewGroup[@content-desc="Missing"])[2]'
        self.keys='Normal'
        self.remote_key='(//android.view.ViewGroup[@content-desc="NA"])[5]'
        self.switches='(//android.view.ViewGroup[@content-desc="NA"])[3]'
        self.accelator_cond='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.break_cond='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.rear_break_lever='(//android.view.ViewGroup[@content-desc="Missing"])[4]'
        self.current_bike_cond='Needs Repair'
        self.rc_status='None'
        self.insurance= '(//android.view.ViewGroup[@content-desc="None"])[2]'
        self.hypothecation='No'
        self.hpa_bank='Axis Bank Ltd'
        self.Step3_submit='Submit'
        self.complete_valuate_msg='//android.widget.TextView[@resource-id="toastText2"]'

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
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image2).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image3).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image4).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)

    def scroll_to_bottom(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.image5).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image6).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image7).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image8).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)

    def scroll_to_bottom1(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.image9).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image10).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image11).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image12).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image13).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image14).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)

    def scroll_to_bottom2(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.image15).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step1_save).click()

    def Step2_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_type).click()
        time.sleep(1)
        search_box=self.driver.find_element(AppiumBy.XPATH, self.location).send_keys("Bangalore")
        time.sleep(1)
        search_box.click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.set_location).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.color).send_keys("White")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.transmission_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Odometer).send_keys("250")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_reg_no).send_keys("4321")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.chassiss_no).send_keys("KNMAT2MT0JP567890")
        time.sleep(1)

    def scroll_to_bottom3(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate2(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.accident).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_inspection).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_summary).send_keys("A vehicle is used to transport people or goods. It is identified by details like registration, chassis, and engine numbers and can be personal or commercial, new or used.")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step2_save).click()

    def Step3_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.fuel_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_no).send_keys("K12MN345678")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_cc).send_keys("300")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Engine_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.fuel_tank_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.silencer).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.silencer_cover).click()

    def scroll_to_bottom4(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.kick_start_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.gear_shift_lever).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.charger).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.major_issue).click()
        time.sleep(1)

    def scroll_to_bottom5(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate3(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.front_scoop).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.rear_shock).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.disc_break_front).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.disc_break_rear).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.body_type).click()

    def scroll_to_bottom6(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.fark_bend).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre1).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre2).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.battery).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.keys).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.remote_key).click()

    def scroll_to_bottom7(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate5(self):
        self.driver.find_element(AppiumBy.XPATH, self.switches).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.accelator_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.break_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rear_break_lever).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.current_bike_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.rc_status).click()

    def scroll_to_bottom8(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate6(self):
        self.driver.find_element(AppiumBy.XPATH, self.insurance).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.hypothecation).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.hpa_bank).click()

    def scroll_to_bottom9(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate7(self):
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




