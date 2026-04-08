import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver import Keys


class my_Lead_Screen1:
    def __init__(self,driver):
        self.driver = driver
        self.valuate='(//android.view.ViewGroup[@content-desc="Valuate Now"])[1]'
        self.video='//android.widget.TextView[@text="Click here to upload video"]'
        self.vid_btn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[4]'
        self.img_btn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[2]'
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
        self.image15='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[7]/android.view.ViewGroup/android.widget.ImageView'
        self.image16='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.image17='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[13]/android.view.ViewGroup/android.widget.ImageView'
        self.image18='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[16]/android.view.ViewGroup/android.widget.ImageView'
        self.Step1_save='Save And Continue'
        self.Veh_Insp_loc='Client office'
        self.location='//android.widget.EditText[@text="Search for a Location"]'
        self.pick_locaton='//android.widget.TextView[@text="Mandya, Karnataka, India"]'
        self.odometer_reading='//android.widget.EditText[@text="Enter Odometer Reading"]'
        self.veh_reg_no='//android.widget.EditText[@text="Enter Vehicle Registration Number"]'
        self.chassiss_no='//android.widget.EditText[@text="Enter Chassis Number"]'
        self.accident='Yes'
        self.Major_issues='HIGH VALUE PARTS MISSING'
        self.veh_summary='//android.widget.EditText[@text="Enter Vehicle Summary"]'
        self.Step2_save='Save And Continue'
        self.fuel_type='Petrol'
        self.Engine_number='//android.widget.EditText[@text="Enter Engine Number"]'
        self.Engine_cc='//android.widget.EditText[@text="Enter Engine CC"]'
        self.transmission='Automatic'
        self.veh_type='Company Body'
        self.top_hood_canopy='Soft Cover Body'
        self.top_hood_canopy_cond='Very Bad'
        self.top_hood_canopy_appearence='BLACK'
        self.refrigeration_unit='Yes'
        self.front_boonet='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.lamps='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.wind_screen_frame='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.right_panel='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.right_rear_mudgaurd='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.rear_body='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.rear_engine='(//android.view.ViewGroup[@content-desc="Bad"])[5]'
        self.left_panel='(//android.view.ViewGroup[@content-desc="Average"])[6]'
        self.left_rear_mudgaurd='(//android.view.ViewGroup[@content-desc="Bad"])[2]'
        self.front_glass_shield='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.running_board_cond='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.load_body_cond='(//android.view.ViewGroup[@content-desc="Bad"])[5]'
        self.load_floor='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.load_side_panel_right='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.load_side_panel_left='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.body_type='FULL BODY'
        self.automatic_unloader='Yes'
        self.num_tyres='//android.widget.EditText[@text="Enter Number of Tyres"]'
        self.rear_bumper_guard='(//android.view.ViewGroup[@content-desc="Average"])[1]'
        self.paint_cond='(//android.view.ViewGroup[@content-desc="Bad"])[2]'
        self.steering='Manual'
        self.handlebar='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.dashboard='(//android.view.ViewGroup[@content-desc="Bad"])[4]'
        self.pull_start_lever='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.driver_seat='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.front_floor='(//android.view.ViewGroup[@content-desc="Bad"])[5]'
        self.passenger_seat='(//android.view.ViewGroup[@content-desc="Average"])[6]'
        self.passenger_seat_floor='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.num_of_seats='//android.widget.EditText[@text="Enter Number of Seats"]'
        self.passenger_carrying_capacity='//android.widget.EditText[@text="Enter Passenger Carrying Capacity"]'
        self.keys='Available'
        self.switches='Yes'
        self.electric_start='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.meter_type='Digital'
        self.meter='(//android.view.ViewGroup[@content-desc="Working"])[1]'
        self.front_rh_indicator='(//android.view.ViewGroup[@content-desc="Not Working"])[2]'
        self.front_lh_indicator='(//android.view.ViewGroup[@content-desc="Working"])[3]'
        self.lh_rear_indicator='(//android.view.ViewGroup[@content-desc="Not Working"])[4]'
        self.rh_rear_indicator='(//android.view.ViewGroup[@content-desc="Not Working"])[5]'
        self.chassiss_cond='(//android.view.ViewGroup[@content-desc="Very Bad"])[1]'
        self.Engine_cond='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.transmission_cond='(//android.view.ViewGroup[@content-desc="Good"])[3]'
        self.gear_lever='(//android.view.ViewGroup[@content-desc="Good"])[4]'
        self.Electric_charger='No'
        self.shock_absorber='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.clutch_engagement='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.front_break='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.rear_break='(//android.view.ViewGroup[@content-desc="Good"])[4]'
        self.accelerator_cond='(//android.view.ViewGroup[@content-desc="Bad"])[5]'
        self.gear_shift='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.parking_break='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.battery='Discharged'
        self.current_veh_cond='Needs Repair'
        self.rc_status='Xerox Copy'
        self.insurance= 'Company'
        self.hypothecation='Yes'
        self.hpa_bank='Tata Capital Financial Services Ltd'
        self.fc_validity='//android.widget.EditText[@text="Enter FC Validity"]'
        self.tyre1='(//android.view.ViewGroup[@content-desc="50%"])[1]'
        self.tyre2='(//android.view.ViewGroup[@content-desc="75%"])[2]'
        self.tyre3='(//android.view.ViewGroup[@content-desc="25%"])[3]'
        self.step3_submit='Submit'

    def Valuate(self):
        self.driver.find_element(AppiumBy.XPATH, self.valuate).click()
        time.sleep(2)

    def video_upload(self):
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
        time.sleep(10)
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
        time.sleep(10)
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
        self.driver.find_element(AppiumBy.XPATH, self.image16).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image17).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)
        self.driver.find_element(AppiumBy.XPATH, self.image18).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(10)

    def scroll_to_bottom3(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_save_and_con(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step1_save).click()
        time.sleep(2)

    def Step2_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Veh_Insp_loc).click()
        time.sleep(1)
        search_box=self.driver.find_element(AppiumBy.XPATH, self.location).send_keys("Mandya")
        time.sleep(1)
        search_box.click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.pick_locaton).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.odometer_reading).send_keys("200")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_reg_no).send_keys("5432")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH,self.chassiss_no).send_keys("KNMAT2MT0JP567890")
        time.sleep(1)

    def scroll_to_bottom4(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate2(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.accident).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Major_issues).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_summary).send_keys("A vehicle is used to transport people or goods. It is identified by details like registration, chassis, and engine numbers and can be personal or commercial, new or used.")

    def scroll_to_bottom5(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate3(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step2_save).click()

    def Step3_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.fuel_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_number).send_keys("G4FCU123456")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_cc).send_keys("123456")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.transmission).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.top_hood_canopy).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.top_hood_canopy_cond).click()
        time.sleep(1)

    def scroll_to_bottom6(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate2(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.top_hood_canopy_appearence).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.refrigeration_unit).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_boonet).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.lamps).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.wind_screen_frame).click()
        time.sleep(1)

    def scroll_to_bottom7(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.right_panel).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.right_rear_mudgaurd).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rear_body).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rear_engine).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.left_panel).click()
        time.sleep(1)

    def scroll_to_bottom8(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.left_rear_mudgaurd).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_glass_shield).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.running_board_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.load_body_cond).click()
        time.sleep(1)

    def scroll_to_bottom9(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate5(self):
        self.driver.find_element(AppiumBy.XPATH, self.load_floor).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.load_side_panel_right).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.load_side_panel_left).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.body_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.automatic_unloader).click()
        time.sleep(1)

    def scroll_to_bottom10(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate6(self):
        self.driver.find_element(AppiumBy.XPATH, self.num_tyres).send_keys("3")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rear_bumper_guard).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.paint_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.steering).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.handlebar).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.dashboard).click()
        time.sleep(1)

    def scroll_to_bottom11(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate7(self):
        self.driver.find_element(AppiumBy.XPATH, self.pull_start_lever).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.driver_seat).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_floor).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.passenger_seat).click()

    def scroll_to_bottom12(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate8(self):
        self.driver.find_element(AppiumBy.XPATH, self.passenger_seat_floor).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.num_of_seats).send_keys("2")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.passenger_carrying_capacity).send_keys("25kg")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.keys).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.switches).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.electric_start).click()
        time.sleep(1)

    def scroll_to_bottom13(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate9(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.meter_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.meter).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_rh_indicator).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_lh_indicator).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.lh_rear_indicator).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rh_rear_indicator).click()
        time.sleep(1)

    def scroll_to_bottom14(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate10(self):
        self.driver.find_element(AppiumBy.XPATH, self.chassiss_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.transmission_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.gear_lever).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Electric_charger).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.shock_absorber).click()
        time.sleep(1)

    def scroll_to_bottom15(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate11(self):
        self.driver.find_element(AppiumBy.XPATH, self.clutch_engagement).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_break).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rear_break).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.accelerator_cond).click()
        time.sleep(1)

    def scroll_to_bottom16(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate12(self):
        self.driver.find_element(AppiumBy.XPATH, self.gear_shift).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.parking_break).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.battery).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.current_veh_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.rc_status).click()
        time.sleep(1)

    def scroll_to_bottom17(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate13(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.insurance).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.hypothecation).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.hpa_bank).click()
        time.sleep(1)

    def scroll_to_bottom18(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate14(self):
        self.driver.find_element(AppiumBy.XPATH, self.fc_validity).send_keys("2026")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre1).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre2).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre3).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.step3_submit).click()
        time.sleep(1)






