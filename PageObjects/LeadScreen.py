import time
from appium.webdriver.common.appiumby import AppiumBy

class my_Lead_Screen:
    def __init__(self,driver):
        self.driver=driver
        self.call_symbol='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup[2]/android.widget.ImageView'
        self.close_symbol='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[2]/android.widget.ImageView'
        self.call='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[3]/android.widget.ImageView'
        self.Valuate_now_without_payment='(//android.widget.TextView[@text="Valuate Now"])[2]'
        self.warning_msg='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]'
        self.Payment_btn='(//android.view.ViewGroup[@content-desc="Payment"])[1]'
        self.Payment_cancel='//android.widget.ImageView'
        self.Payment_Not_Received='//android.widget.TextView[@text="Not Received"]'
        self.Upadte_not_received='//android.widget.TextView[@text="Update"]'
        self.Payment_received='//android.widget.TextView[@text="Received"]'
        self.Payment_online='//android.widget.TextView[@text="Online"]'
        self.Payment_cash='//android.widget.TextView[@text="Cash"]'
        self.Collect_Btn='//android.view.ViewGroup[@content-desc="Collect"]'
        self.Valuate_Btn='(//android.view.ViewGroup[@content-desc="Valuate Now"])[1]'
        self.capture_vid_btn='//android.widget.TextView[@text="Click here to upload video"]'
        self.vid_btn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[4]'
        self.image_btn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[2]'
        self.image1='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[4]/android.view.ViewGroup/android.widget.ImageView'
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
        self.image15='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[3]/android.view.ViewGroup/android.widget.ImageView'
        self.image16='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[6]/android.view.ViewGroup/android.widget.ImageView'
        self.image17='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[9]/android.view.ViewGroup/android.widget.ImageView'
        self.image18='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[12]/android.view.ViewGroup/android.widget.ImageView'
        self.image19='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup/android.widget.ImageView'
        self.image20='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[4]/android.view.ViewGroup/android.widget.ImageView'
        self.image21='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[7]/android.view.ViewGroup/android.widget.ImageView'
        self.image22='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.image23='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[7]/android.view.ViewGroup/android.widget.ImageView'
        self.save_con_btn='Save And Continue'
        self.Veh_type='Scooter'
        self.location='//android.widget.EditText[@text="Search for a Location"]'
        self.set_location='//android.widget.TextView[@text="Mysore, Karnataka, India"]'
        self.color='//android.widget.EditText[@text="Enter Color"]'
        self.odometer='//android.widget.EditText[@text="Enter Odometer Reading"]'
        self.Veh_reg_no='//android.widget.EditText[@text="Enter Vehicle Registration Number"]'
        self.chassis_no='//android.widget.EditText[@text="Enter Chassis Number"]'
        self.Engine_no='//android.widget.EditText[@text="Enter Engine Number / Motor sr. no"]'
        self.accident='No'
        self.Maj_issue='NO DAMAGE VEHICLE'
        self.Veh_Ins_Loc='Highway'
        self.Veh_Summary='//android.widget.EditText[@text="Enter Vehicle Summary"]'
        self.step2_save_con_btn='Save And Continue'
        self.fuel_type='Petrol'
        self.front_boonet='(//android.view.ViewGroup[@content-desc="Average"])[1]'
        self.bumper_front='(//android.view.ViewGroup[@content-desc="Missing"])[2]'
        self.lamps_head='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.lamps_tail='(//android.view.ViewGroup[@content-desc="Bad"])[4]'
        self.RH_side='(//android.view.ViewGroup[@content-desc="Good"])[5]'
        self.LH_side='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.rear_boonet='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.bumper_rear='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.wind_shield='Replaced'
        self.wind_shield_cond='(//android.view.ViewGroup[@content-desc="Average"])[5]'
        self.sun_roof='Not Available'
        self.pint='(//android.view.ViewGroup[@content-desc="Original"])[2]'
        self.pint_cond='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.Num_tyres='//android.widget.EditText[@text="Enter Number of Tyres"]'
        self.rem_tyre_cond='//android.view.ViewGroup[@content-desc="50%"]'
        self.steering='(//android.view.ViewGroup[@content-desc="Good"])[1]'
        self.dashboard='(//android.view.ViewGroup[@content-desc="Very Good"])[2]'
        self.Interiors_trims='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.seat='Leather'
        self.seat_cond='(//android.view.ViewGroup[@content-desc="Good"])[4]'
        self.audio_seat_cover='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.abs='(//android.view.ViewGroup[@content-desc="Yes"])[1]'
        self.alloy_wheels='(//android.view.ViewGroup[@content-desc="No"])[2]'
        self.esp='(//android.view.ViewGroup[@content-desc="Yes"])[3]'
        self.air_bags='(//android.view.ViewGroup[@content-desc="No"])[4]'
        self.reserve_parking='(//android.view.ViewGroup[@content-desc="Yes"])[5]'
        self.cruise_control='(//android.view.ViewGroup[@content-desc="No"])[3]'
        self.test_ride='(//android.view.ViewGroup[@content-desc="Yes"])[4]'
        self.Num_seats='//android.widget.EditText[@text="Enter No.of Seats"]'
        self.Engine_cond='(//android.view.ViewGroup[@content-desc="Average"])[1]'
        self.transmission='Trans Not Available'
        self.transmission1='NA'
        self.AC_blower='(//android.view.ViewGroup[@content-desc="NA"])[2]'
        self.cooling='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.heater='(//android.view.ViewGroup[@content-desc="Bad"])[4]'
        self.suspension='(//android.view.ViewGroup[@content-desc="Good"])[5]'
        self.Chassis_vehicle_frame='(//android.view.ViewGroup[@content-desc="Average"])[6]'
        self.Breaks_cond='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.Iginition_Fuel_sys='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.head_tail_lamp='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.power_window='(//android.view.ViewGroup[@content-desc="Good"])[5]'
        self.Music_sys='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.electric_charge='No'
        self.battery='Key not available'
        self.starter='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.alternator='(//android.view.ViewGroup[@content-desc="Good"])[4]'
        self.insurence='Company'
        self.current_veh_cond='Need Repairs'
        self.RC_status='Original'
        self.LPG_CNG_avl='(//android.view.ViewGroup[@content-desc="No"])[1]'
        self.LPG_CNG_endrosed='(//android.view.ViewGroup[@content-desc="No"])[2]'
        self.Hypothecation='(//android.view.ViewGroup[@content-desc="Yes"])[3]'
        self.HPA_Bank='ICICI Bank Ltd'
        self.submit='Submit'

    def scroll_to_bottom(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(6)')

    def scroll_to_top(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToBeginning(6)')

    def call_action(self):
        self.driver.find_element(AppiumBy.XPATH, self.call_symbol).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.close_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.call_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.call).click()

    def Valuate_Without_Payment(self):
        self.driver.find_element(AppiumBy.XPATH, self.Valuate_now_without_payment).click()
        print("Valuate without Payment")
        valuate_without_payment = self.driver.find_element(AppiumBy.XPATH, self.warning_msg).text
        print("Warning Message Captured:", valuate_without_payment)
        if valuate_without_payment.is_displayed():
            print("Test Passed: warning message displayed")
        else:
            print("Test Failed: warning message is not displayed")

    def Payment_method(self):
        self.driver.find_element(AppiumBy.XPATH, self.Payment_btn).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH,self.Payment_cancel).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.Payment_btn).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.Payment_Not_Received).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Upadte_not_received).click()
        time.sleep(1)

    def Payment_method2(self):
        self.driver.find_element(AppiumBy.XPATH, self.Payment_btn).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.Payment_received).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.Payment_cash).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.Collect_Btn).click()

    def Valuate(self):
        self.driver.find_element(AppiumBy.XPATH, self.Valuate_Btn).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.capture_vid_btn).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.vid_btn).click()
        time.sleep(80)
        self.driver.find_element(AppiumBy.XPATH, self.image1).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image2).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image3).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image4).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)

    def scroll_to_bottom1(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def valuate1(self):
        self.driver.find_element(AppiumBy.XPATH, self.image5).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image6).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image7).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image8).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)

    def scroll_to_bottom2(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.image9).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image10).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image11).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image12).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image13).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image14).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)

    def scroll_to_bottom3(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.image15).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image16).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image17).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image18).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)

    def scroll_to_bottom4(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.image19).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image20).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image21).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image22).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)

    def scroll_to_bottom5(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(2)')
        time.sleep(2)

    def valuate5(self):
        self.driver.find_element(AppiumBy.XPATH, self.image23).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image_btn).click()
        time.sleep(15)

    def save_continue_button(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.save_con_btn).click()

    def Step2_valuate(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Veh_type).click()
        time.sleep(1)
        search_box = self.driver.find_element(AppiumBy.XPATH, self.location).send_keys("Mysore")
        time.sleep(1)
        search_box.click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.set_location).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.color).send_keys("Black")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.odometer).send_keys("120")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Veh_reg_no).send_keys("1234")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.chassis_no).send_keys("MBJAXXMR6KJ987654")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_no).send_keys("D13A987654")
        time.sleep(1)

    def scroll_to_bottom6(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.accident).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Maj_issue).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Veh_Ins_Loc).click()
        time.sleep(1)

    def scroll_to_bottom7(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.Veh_Summary).send_keys("A vehicle is a machine used to transport people or goods from one place to another.")
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.step2_save_con_btn).click()

    def Step3_valuate(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.fuel_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_boonet).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.bumper_front).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.lamps_head).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.lamps_tail).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.RH_side).click()
        time.sleep(1)

    def scroll_to_bottom8(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate1(self):
        self.driver.find_element(AppiumBy.XPATH, self.LH_side).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rear_boonet).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.bumper_rear).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.wind_shield).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.wind_shield_cond).click()
        time.sleep(1)

    def scroll_to_bottom9(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate2(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.sun_roof).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.pint).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.pint_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Num_tyres).send_keys("2")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rem_tyre_cond).click()
        time.sleep(1)

    def scroll_to_bottom10(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.steering).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.dashboard).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Interiors_trims).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.seat).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.seat_cond).click()
        time.sleep(1)

    def scroll_to_bottom11(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.audio_seat_cover).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.abs).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.alloy_wheels).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.esp).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.air_bags).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.reserve_parking).click()
        time.sleep(1)

    def scroll_to_bottom12(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate5(self):
        self.driver.find_element(AppiumBy.XPATH, self.cruise_control).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.test_ride).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Num_seats).send_keys("2")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.transmission).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.transmission1).click()
        time.sleep(1)

    def scroll_to_bottom13(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate6(self):
        self.driver.find_element(AppiumBy.XPATH, self.AC_blower).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.cooling).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.heater).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.suspension).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Chassis_vehicle_frame).click()
        time.sleep(1)

    def scroll_to_bottom14(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate7(self):
        self.driver.find_element(AppiumBy.XPATH, self.Breaks_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Iginition_Fuel_sys).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.head_tail_lamp).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.power_window).click()
        time.sleep(1)

    def scroll_to_bottom15(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate8(self):
        self.driver.find_element(AppiumBy.XPATH, self.Music_sys).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.electric_charge).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID,self.battery).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.starter).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.alternator).click()
        time.sleep(1)

    def scroll_to_bottom16(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate9(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.insurence).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.current_veh_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.RC_status).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.LPG_CNG_avl).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.LPG_CNG_endrosed).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Hypothecation).click()
        time.sleep(1)

    def scroll_to_bottom17(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate10(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.HPA_Bank).click()
        time.sleep(1)

    def scroll_to_bottom18(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(1)

    def Step3_valuate11(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.submit).click()
        time.sleep(1)


























