import time
from appium.webdriver.common.appiumby import AppiumBy

class my_Lead_Screen5:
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
        self.image5='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[16]/android.view.ViewGroup/android.widget.ImageView'
        self.image6='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[19]/android.view.ViewGroup/android.widget.ImageView'
        self.image7='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[9]/android.view.ViewGroup/android.widget.ImageView'
        self.image8='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[12]/android.view.ViewGroup/android.widget.ImageView'
        self.image9='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[15]/android.view.ViewGroup/android.widget.ImageView'
        self.image10='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[18]/android.view.ViewGroup/android.widget.ImageView'
        self.image11='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[7]/android.view.ViewGroup/android.widget.ImageView'
        self.image12='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.image13='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[13]/android.view.ViewGroup/android.widget.ImageView'
        self.image14='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[16]/android.view.ViewGroup/android.widget.ImageView'
        self.image15='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[19]/android.view.ViewGroup/android.widget.ImageView'
        self.image16='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[22]/android.view.ViewGroup/android.widget.ImageView'
        self.image17='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[9]/android.view.ViewGroup/android.widget.ImageView'
        self.image18='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[12]/android.view.ViewGroup/android.widget.ImageView'
        self.image19='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[15]/android.view.ViewGroup/android.widget.ImageView'
        self.image20='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[22]/android.view.ViewGroup/android.widget.ImageView'
        self.Step1_save='Save And Continue'
        self.complete_step1_msg = '//android.widget.TextView[@resource-id="toastText2"]'
        self.veh_type='Transport'
        self.veh_category='(//android.view.ViewGroup[@content-desc="BUS"])[1]'
        self.body_type='PASSENGER BUS'
        self.location='//android.widget.EditText[@text="Search for a Location"]'
        self.set_location='//android.widget.TextView[@text="Mandya, Karnataka, India"]'
        self.color='Black'
        self.transmission='AUTOMATIC'
        self.Odometer_reading='//android.widget.EditText[@text="Enter Odometer Reading"]'
        self.fuel_type='Diesel'
        self.veh_reg_num='//android.widget.EditText[@text="Enter Vehicle Registration Number"]'
        self.chassis_num='//android.widget.EditText[@text="Enter Chassis Number"]'
        self.Engine_num='//android.widget.EditText[@text="Enter Engine Number"]'
        self.Accident='No'
        self.Major_issue='CHASSIS MISALIGNED DURING REPAIR JOB'
        self.veh_ins_loc='Service station'
        self.veh_summary='//android.widget.EditText[@text="Enter Vehicle Summary"]'
        self.Step2_save='Save And Continue'
        self.complete_step2_msg = '//android.widget.TextView[@resource-id="toastText2"]'
        self.load_body_build='Normal Body'
        self.refrigeration_unit='No'
        self.tail_gate='(//android.view.ViewGroup[@content-desc="Average"])[1]'
        self.left_side_gate_cond='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.right_side_gate_cond='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.load_floor='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.overall_load_body='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.chassis_cond='(//android.view.ViewGroup[@content-desc="Very Bad"])[4]'
        self.num_tyres='//android.widget.EditText[@text="Enter Number of Tyres"]'
        self.bumper_front='(//android.view.ViewGroup[@content-desc="Good"])[5]'
        self.lamps_head='(//android.view.ViewGroup[@content-desc="Average"])[6]'
        self.door_left='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.door_right='(//android.view.ViewGroup[@content-desc="Very Bad"])[4]'
        self.dashboard='(//android.view.ViewGroup[@content-desc="Average"])[5]'
        self.abs='no'
        self.ac='(//android.view.ViewGroup[@content-desc="no"])[2]'
        self.num_seats='//android.widget.EditText[@text="Enter Number of Seats"]'
        self.seat_configuration='//android.widget.EditText[@text="Enter Seat Configuration"]'
        self.driver_seat='(//android.view.ViewGroup[@content-desc="Bad"])[2]'
        self.co_driver_seat='(//android.view.ViewGroup[@content-desc="None"])[2]'
        self.Engine_cond='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.Engine_oil_leak='no'
        self.radiator_cond='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.diesel_pump='(//android.view.ViewGroup[@content-desc="Bad"])[4]'
        self.ignition_sys='(//android.view.ViewGroup[@content-desc="Very Bad"])[3]'
        self.transmission='(//android.view.ViewGroup[@content-desc="Average"])[5]'
        self.gear_shift_level='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.clutch_engagement='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.steering_type='Manual'
        self.steering_cond='(//android.view.ViewGroup[@content-desc="Average"])[5]'
        self.break_type='Normal'
        self.breaks_cond='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.axle_conf='(//android.view.ViewGroup[@content-desc="6x4"])[2]'
        self.differential='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.suspension='(//android.view.ViewGroup[@content-desc="Bad"])[4]'
        self.battery='Discharged'
        self.starter_motor='(//android.view.ViewGroup[@content-desc="Bad"])[2]'
        self.alternator='(//android.view.ViewGroup[@content-desc="None"])[2]'
        self.tanker_body_type='Stainless Steel'
        self.vehicle_cranks='(//android.widget.TextView[@text="yes"])[1]'
        self.drives_forward='(//android.view.ViewGroup[@content-desc="yes"])[2]'
        self.drives_reverse='(//android.view.ViewGroup[@content-desc="yes"])[3]'
        self.break_pedal_func='(//android.view.ViewGroup[@content-desc="no"])[4]'
        self.current_veh_cond='Running'
        self.RC_status='Duplicate'
        self.insurance='Third Party'
        self.hypothecation='no'
        self.hpa_bank='Tata Capital Financial Services Ltd'
        self.Step3_submit = 'Submit'
        self.complete_valuate_msg = '//android.widget.TextView[@resource-id="toastText2"]'
        self.tyre1='(//android.view.ViewGroup[@content-desc="0%"])[1]'
        self.tyre2='(//android.view.ViewGroup[@content-desc="25%"])[2]'
        self.tyre3='(//android.view.ViewGroup[@content-desc="50%"])[3]'
        self.tyre4='(//android.view.ViewGroup[@content-desc="75%"])[4]'
        self.tyre5='(//android.view.ViewGroup[@content-desc="90%"])[5]'
        self.tyre6='(//android.view.ViewGroup[@content-desc="75%"])[6]'
        self.tyre7='(//android.view.ViewGroup[@content-desc="50%"])[6]'
        self.tyre8='(//android.view.ViewGroup[@content-desc="25%"])[7]'

    def valuate_now(self):
        self.driver.find_element(AppiumBy.XPATH, self.valuate_btn).click()
        time.sleep(5)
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
        self.driver.find_element(AppiumBy.XPATH, self.image5).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image6).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)

    def scroll_to_bottom(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.image7).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image8).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image9).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image10).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)

    def scroll_to_bottom1(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate3(self):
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
        self.driver.find_element(AppiumBy.XPATH, self.image15).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(12)
        self.driver.find_element(AppiumBy.XPATH, self.image16).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        time.sleep(15)

    def scroll_to_bottom2(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.image17).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image18).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)
        self.driver.find_element(AppiumBy.XPATH, self.image19).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)

    def scroll_to_bottom3(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step1_valuate5(self):
        self.driver.find_element(AppiumBy.XPATH, self.image20).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.img_btn).click()
        time.sleep(15)

    def scroll_to_bottom4(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(2)')
        time.sleep(2)

    def Step1_valuate6(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step1_save).click()
        time.sleep(30)
        try:
            step1_completed_msg = self.driver.find_element(AppiumBy.XPATH, self.complete_step1_msg).text

            print("Completed Message:", step1_completed_msg)
            if "updated" in step1_completed_msg:
                print("Stage 1 completed successfully")
            else:
                print("Incorrect message displayed")

        except Exception as e:
            print("completed message not displayed")
            print("Exception:", e)
            assert False, "completed message missing"

    def Step2_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_category).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.body_type).click()
        time.sleep(1)

    def scroll_to_bottom5(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate2(self):
        search_box = self.driver.find_element(AppiumBy.XPATH, self.location).send_keys("Mandya")
        time.sleep(2)
        search_box.click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.set_location).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.color).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.transmission).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Odometer_reading).send_keys("220")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.fuel_type).click()
        time.sleep(1)

    def scroll_to_bottom6(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.veh_reg_num).send_keys("4567")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.chassis_num).send_keys("SALWA2EF9GA123456")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_num).send_keys("BS6E12345")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Accident).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Major_issue).click()
        time.sleep(1)

    def scroll_to_bottom7(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate4(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_ins_loc).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_summary).send_keys("A vehicle is a machine designed to transport people or goods from one place to another.")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step2_save).click()
        time.sleep(5)
        try:
            step2_completed_msg = self.driver.find_element(AppiumBy.XPATH, self.complete_step2_msg).text

            print("Completed Message:", step2_completed_msg)
            if "updated" in step2_completed_msg:
                print("Stage 2 completed successfully")
            else:
                print("Incorrect message displayed")

        except Exception as e:
            print("completed message not displayed")
            print("Exception:", e)
            assert False, "completed message missing"

    def Step3_valuate1(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.load_body_build).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.refrigeration_unit).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tail_gate).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.left_side_gate_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.right_side_gate_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.load_floor).click()
        time.sleep(1)

    def scroll_to_bottom8(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.overall_load_body).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.chassis_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.num_tyres).send_keys("8")
        # time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.bumper_front).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.lamps_head).click()
        time.sleep(1)

    def scroll_to_bottom9(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.door_left).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.door_right).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.dashboard).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.abs).click()
        time.sleep(1)

    def scroll_to_bottom10(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate4(self):
        self.driver.find_element(AppiumBy.XPATH, self.ac).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.num_seats).send_keys("20")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.seat_configuration).send_keys("25")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.driver_seat).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.co_driver_seat).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_cond).click()
        time.sleep(1)

    def scroll_to_bottom11(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate5(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Engine_oil_leak).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.radiator_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.diesel_pump).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.ignition_sys).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.transmission).click()
        time.sleep(1)

    def scroll_to_bottom12(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate6(self):
        self.driver.find_element(AppiumBy.XPATH, self.gear_shift_level).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.clutch_engagement).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.steering_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.steering_cond).click()

    def scroll_to_bottom13(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate7(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.break_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.breaks_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.axle_conf).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.differential).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.suspension).click()

    def scroll_to_bottom14(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate8(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.battery).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.starter_motor).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.alternator).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.tanker_body_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.vehicle_cranks).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.drives_forward).click()
        time.sleep(1)

    def scroll_to_bottom15(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate9(self):
        self.driver.find_element(AppiumBy.XPATH, self.drives_reverse).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.break_pedal_func).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.current_veh_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.RC_status).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.insurance).click()
        time.sleep(1)

    def scroll_to_bottom16(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate10(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.hypothecation).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.hpa_bank).click()
        time.sleep(1)

    def scroll_to_bottom17(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate11(self):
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

    def scroll_to_bottom18(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate12(self):
        self.driver.find_element(AppiumBy.XPATH, self.tyre7).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre8).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step3_submit).click()
        time.sleep(5)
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
















