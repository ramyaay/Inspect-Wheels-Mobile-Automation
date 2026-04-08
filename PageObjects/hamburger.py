import time
import allure
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver import Keys


class HamburgerElements:
    def __init__(self,driver):
        self.driver=driver
        self.Hamburger1='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[1]/android.widget.ImageView'
        self.home_ele='Home'
        self.support_ele='Support'
        self.support_issue1='//android.widget.TextView[@text="Lead completed but not moved to SO confirmation"]'
        self.support_issue2='//android.widget.TextView[@text="camera leading issue"]'
        self.support_issue3='//android.widget.TextView[@text="App is crashing while capturing the images"]'
        self.support_issue4='//android.widget.TextView[@text="Other issues"]'
        self.support_remarks='//android.widget.EditText[@text="Remarks"]'
        self.support_remarks1='//android.widget.EditText[@text="Remarks"]'
        self.support_lead='//android.view.ViewGroup[@content-desc="Select lead for the issue"]'
        self.support_sel_lead='//android.widget.TextView[@text="4WRTL0000165"]'
        self.support_submit='Submit'
        self.support_success='//android.widget.TextView[@resource-id="toastText1"]'
        self.FAQ_ele='FAQ'
        self.FAQ_ele1='//android.widget.TextView[@text="1. What is the InspectWheels App?"]'
        self.FAQ_ele2='//android.widget.TextView[@text="2. What is my role as a Valuator in this app?"]'
        self.FAQ_ele3='//android.widget.TextView[@text="3. Why use the InspectWheels?"]'
        self.privacy='Privacy Policy'
        self.Terms_Cond='Terms & Conditions'
        self.Back_Btn='//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]'
        self.profile_inf='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup/android.view.ViewGroup/android.widget.ImageView'
        self.profile_back_btn='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[1]/android.widget.ImageView'
        self.Complete_lead='Completed Leads'
        self.Edit_profile='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ImageView'
        self.back_symbol='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[2]/android.widget.ImageView'
        self.camera='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[5]/android.widget.ImageView'
        self.shutter='Take photo'
        self.camera_pic_done='Done'
        self.upload_pic='Upload'
        self.camera_pic_success_msg='//android.widget.TextView[@resource-id="toastText2"]'
        self.media_img='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[6]'
        self.media_image1='//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/android.view.View[5]/android.view.View[7]/android.view.View[2]/android.view.View'
        self.media_pic_success_msg='//android.widget.TextView[@resource-id="toastText2"]'
        self.failed_msg='//android.widget.TextView[@resource-id="toastText2"]'
        self.delete_symbol='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[3]/android.widget.ImageView'
        self.profile_del_cancel='//android.widget.Button[@resource-id="android:id/button1"]'
        self.profile_del_yes='//android.widget.Button[@resource-id="android:id/button2"]'
        self.delete_success_msg = '//android.widget.TextView[@resource-id="toastText2"]'
        self.delete_failed_msg='//android.widget.TextView[@resource-id="toastText2"]'
        self.filter_symbol='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[3]'
        self.date_symbol='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[4]/android.widget.ImageView'
        self.date='//android.widget.TextView[@text=" 20 "]'
        self.apply_filter='Apply Filter'
        self.clear_filter='Clear'
        self.remove_symbol_of_date='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[4]/android.widget.ImageView'
        self.Month_filter='Select Month'
        self.Month='January'
        self.Month1='//android.widget.TextView[@text="March"]'
        self.Year_filter='Select Year'
        self.Year='//android.widget.TextView[@text="2026"]'
        self.Category_filter='Select Category'
        self.Category='//android.widget.TextView[@text="4 Wheelers"]'
        self.Category1='//android.widget.TextView[@text="2 Wheelers"]'
        self.comp_leads_filter_error='//android.widget.TextView[@resource-id="toastText2"]'
        self.Search_bar='//android.widget.EditText[@text="Search..."]'
        self.Search_click='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]/android.widget.ImageView'
        self.Search_Error_Msg='//android.widget.TextView[@resource-id="toastText2"]'
        self.Search_bar1='//android.widget.EditText[@text="CVRPO0000172"]'

    def Hamburger_elements(self):
        self.driver.find_element(AppiumBy.XPATH, self.Hamburger1).click()
        time.sleep(2)

    def Home(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.home_ele).click()
        time.sleep(3)

    def Support(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.support_ele).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.support_issue1).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.support_lead).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.support_sel_lead).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.support_submit).click()
        time.sleep(3)
        try:
            success_msg = self.driver.find_element(AppiumBy.XPATH, self.support_success).text

            print("Created Message:", success_msg)
            if "Created" in success_msg:
                print("Issue created sucessfully")
            else:
                print("Failed to create issue")

        except Exception as e:
            print("create message not displayed")
            print("Exception:", e)
            assert False, "create message missing"
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.Hamburger1).click()
        time.sleep(2)

    def FAQ(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.FAQ_ele).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.FAQ_ele1).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.FAQ_ele2).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.FAQ_ele3).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.Hamburger1).click()
        time.sleep(3)

    def privacy_policy(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.privacy).click()
        time.sleep(5)

    def scroll_to_bottom1(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(6)')

    def scroll_to_top1(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiScrollable(new UiSelector().scrollable(true)).scrollToBeginning(6)')

    def back_btn_PP(self):
        self.driver.find_element(AppiumBy.XPATH, self.Back_Btn).click()
        allure.attach(self.driver.get_screenshot_as_png(),name="Privacy Policy Back Button",attachment_type=allure.attachment_type.PNG)

    def terms_condition(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Terms_Cond).click()
        time.sleep(5)

    def scroll_to_bottom(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiScrollable(new UiSelector().scrollable(true)).scrollToEnd(6)')

    def scroll_to_top(self):
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiScrollable(new UiSelector().scrollable(true)).scrollToBeginning(6)')

    def back_btn_TC(self):
        self.driver.find_element(AppiumBy.XPATH, self.Back_Btn).click()

    def Profile(self):
        self.driver.find_element(AppiumBy.XPATH,self.profile_inf).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Edit_profile).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.back_symbol).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Edit_profile).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.camera).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.shutter).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.camera_pic_done).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.upload_pic).click()
        time.sleep(5)
        try:
            camera_updated_msg = self.driver.find_element(AppiumBy.XPATH, self.camera_pic_success_msg).text

            print("Captured messages from screen")

            if "updated" in camera_updated_msg:
                print("Updated messages is displayed")
                print("updated message:", camera_updated_msg)
            else:
                print("updated message displayed but text is incorrect")
                print("Updated message:", camera_updated_msg)

        except Exception as e:
            print("update messages not displayed")
            print("Exception:", e)

        self.driver.find_element(AppiumBy.XPATH, self.Edit_profile).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.media_img).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.media_image1).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.upload_pic).click()
        time.sleep(5)
        try:
            media_updated_msg = self.driver.find_element(AppiumBy.XPATH, self.media_pic_success_msg).text

            print("Captured messages from screen")

            if "updated" in media_updated_msg:
                print("Updated messages is displayed")
                print("updated message:", media_updated_msg)
            else:
                print("updated message displayed but text is incorrect")
                print("Updated message:", media_updated_msg)

        except Exception as e:
            print("update messages not displayed")
            print("Exception:", e)

        self.driver.find_element(AppiumBy.XPATH, self.Edit_profile).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.upload_pic).click()
        time.sleep(4)
        try:
            failed_Msg = self.driver.find_element(AppiumBy.XPATH, self.failed_msg).text

            print("Captured messages from screen")

            if "updated" in failed_Msg:
                print("Failed messages is displayed")
                print("Failed message:", failed_Msg)
            else:
                print("Failed message displayed but text is incorrect")
                print("Failed message:", failed_Msg)

        except Exception as e:
            print("failed messages not displayed")
            print("Exception:", e)

        self.driver.find_element(AppiumBy.XPATH, self.Edit_profile).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.delete_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.profile_del_yes).click()
        time.sleep(4)
        try:
            profile_del_success_msg = self.driver.find_element(AppiumBy.XPATH, self.delete_success_msg).text

            print("Captured messages from screen")

            if "deleted" in profile_del_success_msg:
                print("deleted messages is displayed")
                print("deleted message:", profile_del_success_msg)
            else:
                print("deleted message displayed but text is incorrect")
                print("deleted message:", profile_del_success_msg)

        except Exception as e:
            print("deleted messages not displayed")
            print("Exception:", e)

        self.driver.find_element(AppiumBy.XPATH, self.Edit_profile).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.delete_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.profile_del_cancel).click()
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.delete_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.profile_del_yes).click()
        time.sleep(4)
        try:
            profile_del_failed_msg = self.driver.find_element(AppiumBy.XPATH, self.delete_failed_msg).text

            print("Captured messages from screen")

            if "deleted" in profile_del_failed_msg:
                print("failed messages is displayed")
                print("failed message:", profile_del_failed_msg)
            else:
                print("failed message displayed but text is incorrect")
                print("failed message:", profile_del_failed_msg)

        except Exception as e:
            print("failed messages not displayed")
            print("Exception:", e)

        self.driver.find_element(AppiumBy.XPATH, self.profile_back_btn).click()
        time.sleep(2)

    def Completed_leads(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID,self.Complete_lead).click()
        time.sleep(3)

    def Apply_Date_Filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.date_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.date).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.apply_filter).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.remove_symbol_of_date).click()
        time.sleep(4)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.apply_filter).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.date_symbol).click()
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.date).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.clear_filter).click()
        time.sleep(4)

    def Apply_Month_Filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Month_filter).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Month).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.apply_filter).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.clear_filter).click()
        time.sleep(3)

    def Apply_Year_Filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Year_filter).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.Year).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.apply_filter).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.clear_filter).click()
        time.sleep(3)

    def Apply_Category_Filter(self):
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Category_filter).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.Category).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.apply_filter).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.clear_filter).click()
        time.sleep(3)

    def Apply_all_Filters_and_clear(self):
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.date_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.date).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Month_filter).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Month).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Category_filter).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.Category).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.apply_filter).click()
        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.clear_filter).click()
        time.sleep(3)

    def ApplyFilter_get_ErrorMsg(self):
        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.date_symbol).click()
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.date).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Month_filter).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.Month1).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Category_filter).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.XPATH, self.Category1).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.apply_filter).click()
        time.sleep(5)
        try:
            filter_error_msg = self.driver.find_element(AppiumBy.XPATH, self.comp_leads_filter_error).text

            print("Captured messages from screen")

            if "No" in filter_error_msg:
                print("Error messages is displayed")
                print("Error message:", filter_error_msg)
            else:
                print("Error message displayed but text is incorrect")
                print("Error message:", filter_error_msg)

        except Exception as e:
            print("Error messages not displayed")
            print("Exception:", e)

        self.driver.find_element(AppiumBy.XPATH, self.filter_symbol).click()
        time.sleep(3)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.clear_filter).click()
        time.sleep(3)

    def Search_Valid_Data(self):
        self.driver.find_element(AppiumBy.XPATH, self.Search_bar).send_keys("CVRPO0000172")
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.Search_click).click()
        time.sleep(5)

    def Search_Invalid_Data(self):
        search=self.driver.find_element(AppiumBy.XPATH, self.Search_bar1).clear()
        time.sleep(3)
        search.click()
        time.sleep(0.5)
        search.send_keys(Keys.DELETE)
        self.driver.press_keycode(67)
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.Search_bar).send_keys("12345")
        time.sleep(3)
        self.driver.press_keycode(66)
        time.sleep(3)
        try:
            search_errormsg = self.driver.find_element(AppiumBy.XPATH, self.Search_Error_Msg).text

            print("Captured messages from screen")

            if "No" in search_errormsg:
                print("Error messages is displayed")
                print("Error message:", search_errormsg)
            else:
                print("Error message displayed but text is incorrect")
                print("Error message:", search_errormsg)

        except Exception as e:
            print("Error messages not displayed")
            print("Exception:", e)
        time.sleep(4)
        self.driver.find_element(AppiumBy.XPATH, self.Hamburger1).click()
        time.sleep(2)






















