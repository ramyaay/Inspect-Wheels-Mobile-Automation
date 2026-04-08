import time
from appium.webdriver.common.appiumby import AppiumBy

class my_Lead_Screen4:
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
        self.image15='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[3]/android.view.ViewGroup/android.widget.ImageView'
        self.image16='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[6]/android.view.ViewGroup/android.widget.ImageView'
        self.image17='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[9]/android.view.ViewGroup/android.widget.ImageView'
        self.image18='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[3]/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[10]/android.view.ViewGroup/android.widget.ImageView'
        self.Step1_save='Save And Continue'
        self.complete_step1_msg='//android.widget.TextView[@resource-id="toastText2"]'
        self.veh_type='Medium'
        self.trolly='Yes'
        self.location='//android.widget.EditText[@text="Search for a Location"]'
        self.set_location='//android.widget.TextView[@text="Mysore, Karnataka, India"]'
        self.hours_used='//android.widget.EditText[@text="Enter Hours Used"]'
        self.fuel_type='Diesel'
        self.cabin='Open'
        self.veh_reg_no='//android.widget.EditText[@text="Enter Vehicle Registration Number"]'
        self.horse_power='//android.widget.EditText[@text="Enter Horse Power"]'
        self.chassiss_no='//android.widget.EditText[@text="Enter Chassis Number"]'
        self.engine_no='//android.widget.EditText[@text="Enter Engine Number"]'
        self.accident='Yes'
        self.Major_issues='CHASSIS NUMBER CUT & WELDED'
        self.veh_inspection_loc='Police Station'
        self.veh_summary='//android.widget.EditText[@text="Enter Vehicle Summary"]'
        self.Step2_save='Save And Continue'
        self.complete_step2_msg='//android.widget.TextView[@resource-id="toastText2"]'
        self.bumper_front='(//android.view.ViewGroup[@content-desc="Bad"])[1]'
        self.lamps_head='(//android.view.ViewGroup[@content-desc="Average"])[2]'
        self.bumper_grille_cond='(//android.view.ViewGroup[@content-desc="Very Good"])[3]'
        self.brand_logo_cond='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.front_axle_cond='(//android.view.ViewGroup[@content-desc="Average"])[5]'
        self.mudgud_front='(//android.view.ViewGroup[@content-desc="Good"])[6]'
        self.muffler='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.tractor_trolly='(//android.view.ViewGroup[@content-desc="yes"])[1]'
        self.trolly_hook='(//android.view.ViewGroup[@content-desc="no"])[2]'
        self.rotavator='(//android.view.ViewGroup[@content-desc="na"])[3]'
        self.trailer='(//android.view.ViewGroup[@content-desc="yes"])[4]'
        self.running_board_cond='(//android.view.ViewGroup[@content-desc="Average"])[1]'
        self.seat_cond='(//android.view.ViewGroup[@content-desc="Bad"])[2]'
        self.seat_func='(//android.view.ViewGroup[@content-desc="Good"])[3]'
        self.windshield_glass='(//android.view.ViewGroup[@content-desc="yes"])[3]'
        self.steering='(//android.view.ViewGroup[@content-desc="Bad"])[4]'
        self.dashboard='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.battery='Unplugged'
        self.accelerator_pedal='(//android.view.ViewGroup[@content-desc="yes"])[1]'
        self.accelerator_pedal_play='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.break_pedal='(//android.view.ViewGroup[@content-desc="no"])[2]'
        self.break_pedal_play='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.clutch_pedal='(//android.view.ViewGroup[@content-desc="yes"])[3]'
        self.clutch_pedal_play='(//android.view.ViewGroup[@content-desc="Bad"])[2]'
        self.gear_shift_lever='(//android.view.ViewGroup[@content-desc="yes"])[2]'
        self.high_shift_lever='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.tyre1_per='(//android.view.ViewGroup[@content-desc="0%"])[1]'
        self.tyre2_per='(//android.view.ViewGroup[@content-desc="25%"])[2]'
        self.tyre3_per='(//android.view.ViewGroup[@content-desc="50%"])[3]'
        self.tyre4_per='(//android.view.ViewGroup[@content-desc="75%"])[2]'
        self.tyre5_per='(//android.view.ViewGroup[@content-desc="90%"])[3]'
        self.tyre6_per='(//android.view.ViewGroup[@content-desc="75%"])[4]'
        self.tyre7_per='(//android.view.ViewGroup[@content-desc="50%"])[5]'
        self.tyre8_per='(//android.view.ViewGroup[@content-desc="25%"])[6]'
        self.Engine_cond='//android.view.ViewGroup[@content-desc="Average"]'
        self.drive_train='(//android.view.ViewGroup[@content-desc="Good"])[2]'
        self.engine_component_cond='(//android.view.ViewGroup[@content-desc="Bad"])[3]'
        self.drive_option='//android.view.ViewGroup[@content-desc="2WD"]'
        self.under_carriage='(//android.view.ViewGroup[@content-desc="Bad"])[4]'
        self.suspension_front_back='(//android.view.ViewGroup[@content-desc="Average"])[3]'
        self.leakage_hydraulics='//android.view.ViewGroup[@content-desc="yes"]'
        self.pto='(//android.view.ViewGroup[@content-desc="Average"])[4]'
        self.pto_master='(//android.view.ViewGroup[@content-desc="yes"])[2]'
        self.horse_damaged='(//android.view.ViewGroup[@content-desc="no"])[3]'
        self.hydraulic_connection='(//android.view.ViewGroup[@content-desc="yes"])[4]'
        self.hydraulic_hitch='(//android.view.ViewGroup[@content-desc="no"])[5]'
        self.hydraulic_rams='(//android.view.ViewGroup[@content-desc="yes"])[6]'
        self.power_takeoff='(//android.view.ViewGroup[@content-desc="no"])[7]'
        self.tow_bar='(//android.view.ViewGroup[@content-desc="yes"])[3]'
        self.starts='(//android.view.ViewGroup[@content-desc="no"])[4]'
        self.drives_forward='(//android.view.ViewGroup[@content-desc="yes"])[5]'
        self.drives_reverse='(//android.view.ViewGroup[@content-desc="no"])[6]'
        self.break_pedal_func='(//android.view.ViewGroup[@content-desc="yes"])[5]'
        self.current_veh_cond='//android.view.ViewGroup[@content-desc="Need Repairs"]'
        self.RC_status='//android.view.ViewGroup[@content-desc="Duplicate"]'
        self.insurence='//android.view.ViewGroup[@content-desc="Third Party"]'
        self.insurence_validity='//android.widget.EditText[@text="Enter Insurance Validity"]'
        self.hypohecation='(//android.view.ViewGroup[@content-desc="no"])[2]'
        self.hpa='//android.view.ViewGroup[@content-desc="IndusInd Bank Ltd"]'
        self.Step3_submit = 'Submit'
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
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.trolly).click()
        time.sleep(1)
        search_box=self.driver.find_element(AppiumBy.XPATH, self.location).send_keys("Mysore")
        time.sleep(2)
        search_box.click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.set_location).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.hours_used).send_keys("180")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.fuel_type).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.cabin).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_reg_no).send_keys("5678")
        time.sleep(1)

    def scroll_to_bottom5(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.horse_power).send_keys("120")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.chassiss_no).send_keys("MMBJNKB40JD045678")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.engine_no).send_keys("D13A789012")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.accident).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Major_issues).click()
        time.sleep(1)

    def scroll_to_bottom6(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate3(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.veh_inspection_loc).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.veh_summary).send_keys("A vehicle is used to transport people or goods. It is identified by details like registration, chassis, and engine numbers and can be personal or commercial, new or used.")
        time.sleep(1)

    def scroll_to_bottom7(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step2_valuate4(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Step2_save).click()
        time.sleep(3)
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
        self.driver.find_element(AppiumBy.XPATH, self.bumper_front).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.lamps_head).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.bumper_grille_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.brand_logo_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.front_axle_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.mudgud_front).click()
        time.sleep(1)

    def scroll_to_bottom8(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate2(self):
        self.driver.find_element(AppiumBy.XPATH, self.muffler).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tractor_trolly).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.trolly_hook).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.rotavator).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.trailer).click()
        time.sleep(1)

    def scroll_to_bottom9(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate3(self):
        self.driver.find_element(AppiumBy.XPATH, self.running_board_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.seat_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.seat_func).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.windshield_glass).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.steering).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.dashboard).click()
        time.sleep(1)

    def scroll_to_bottom10(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate4(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.battery).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.accelerator_pedal).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.accelerator_pedal_play).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.break_pedal).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.break_pedal_play).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.clutch_pedal).click()
        time.sleep(1)

    def scroll_to_bottom11(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate5(self):
        self.driver.find_element(AppiumBy.XPATH, self.clutch_pedal_play).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.gear_shift_lever).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.high_shift_lever).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre1_per).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre2_per).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre3_per).click()
        time.sleep(1)

    def scroll_to_bottom12(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate6(self):
        self.driver.find_element(AppiumBy.XPATH, self.tyre4_per).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre5_per).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre6_per).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre7_per).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.tyre8_per).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Engine_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.drive_train).click()
        time.sleep(1)

    def scroll_to_bottom13(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate7(self):
        self.driver.find_element(AppiumBy.XPATH, self.engine_component_cond).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.drive_option).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.under_carriage).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.suspension_front_back).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.leakage_hydraulics).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.pto).click()
        time.sleep(1)

    def scroll_to_bottom14(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate8(self):
        self.driver.find_element(AppiumBy.XPATH, self.pto_master).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.horse_damaged).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.hydraulic_connection).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.hydraulic_hitch).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.hydraulic_rams).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.power_takeoff).click()
        time.sleep(1)

    def scroll_to_bottom15(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate9(self):
        self.driver.find_element(AppiumBy.XPATH, self.tow_bar).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.starts).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.drives_forward).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.drives_reverse).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.break_pedal_func).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.current_veh_cond).click()
        time.sleep(1)

    def scroll_to_bottom16(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate10(self):
        self.driver.find_element(AppiumBy.XPATH, self.RC_status).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.insurence).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.insurence_validity).send_keys("2027")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.hypohecation).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.hpa).click()
        time.sleep(1)

    def scroll_to_bottom17(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(1)')
        time.sleep(2)

    def Step3_valuate11(self):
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



