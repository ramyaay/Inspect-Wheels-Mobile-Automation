import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver import Keys


class LoginPage:
    def __init__(self,driver):
        self.driver=driver
        self.inspect='Inspect Wheels'
        self.Username='//android.widget.EditText[@text="Enter user name"]'
        self.Password='//android.widget.EditText[@text="Enter password"]'
        self.Login='Login'
        self.login1='Login'
        self.Hamburger='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[1]/android.widget.ImageView'
        self.LogoutBtn='//android.widget.TextView[@text="Logout"]'
        self.LogoutBtn2='//android.widget.TextView[@text="Logout"]'
        self.username_error = '//android.widget.TextView[@text="Please enter user name"]'
        self.password_error = '//android.widget.TextView[@text="Please enter password"]'
        self.invalid_user='//android.widget.TextView[@resource-id="toastText1"]'
        self.invalid_password='//android.widget.TextView[@resource-id="toastText1"]'
        self.invalid_pwd_user='//android.widget.TextView[@resource-id="toastText1"]'
        self.forgot_pwd='//android.widget.TextView[@text="Forgot password"]'
        self.email='//android.widget.EditText[@text="Enter registered email"]'
        self.email1='//android.widget.EditText[@text="Enter registered email"]'
        self.submit='//android.widget.TextView[@text="Send Request"]'
        self.email_request='//android.widget.TextView[@resource-id="toastText1"]'
        self.back_btn='//android.widget.ImageView'
        self.eye_visible='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[3]/android.widget.ImageView'
        self.eye_close='//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup[3]/android.widget.ImageView'
        self.required_user='//android.widget.TextView[@text="Please enter user name"]'
        self.required_pwd='//android.widget.TextView[@text="Please enter password"]'
        self.user_invalid_path='//android.widget.EditText[@text="ramyadollarbird"]'
        self.pwd_invalid_path='//android.widget.EditText[@text="•••••••••••"]'
        self.user_invalid_path1='//android.widget.EditText[@text="deveshdollarbird"]'
        self.pwd_invalid_path1='//android.widget.EditText[@text="•••••••••"]'
        self.user_invalid_path2='//android.widget.EditText[@text="ramyadollarbird"]'
        self.pwd_invalid_path2='//android.widget.EditText[@text="•••••••"]'
        self.pwd_invalid_path3='//android.widget.EditText[@text="•••••••••••"]'

    def login(self):
        # self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.inspect).click()
        # time.sleep(25)
        self.driver.find_element(AppiumBy.XPATH, self.Username).send_keys("deveshdollarbird")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Password).send_keys("Welcome@123")
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Login).click()
        time.sleep(10)

    def logout(self):
        self.driver.find_element(AppiumBy.XPATH, self.Hamburger).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.LogoutBtn).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.LogoutBtn2).click()

    def default_login(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Login).click()
        time.sleep(5)
        print("Login clicked without credentials")
        try:
            username_msg = self.driver.find_element(AppiumBy.XPATH, self.username_error).text
            password_msg = self.driver.find_element(AppiumBy.XPATH, self.password_error).text

            print("Captured messages from screen")

            if "enter" in username_msg and "enter" in password_msg:
                print("Both Username and Password error messages are displayed")
                print("Username Error:", username_msg)
                print("Password Error:", password_msg)
            else:
                print("Error messages displayed but text is incorrect")
                print("Username Error:", username_msg)
                print("Password Error:", password_msg)

        except Exception as e:
            print("Error messages not displayed")
            print("Exception:", e)

    def invalid_username(self):
        self.driver.find_element(AppiumBy.XPATH, self.Username).send_keys("ramyadollarbird")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Password).send_keys("Welcome@123")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Login).click()
        time.sleep(3)

        print("Login attempted with invalid username and valid password")

        try:
            incorrect_msg = self.driver.find_element(AppiumBy.XPATH, self.invalid_user).text

            print("incorrect Message Captured:", incorrect_msg)

            if "Login failed" in incorrect_msg:
                print("Test Passed: user not found message displayed")
            else:
                print("Test Failed: Unexpected message")

        except Exception as e:
            print("incorrect message not displayed")
            print("Exception:", e)

    def incorrect_password(self):
        self.driver.find_element(AppiumBy.XPATH, self.user_invalid_path).clear()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.pwd_invalid_path).clear()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Username).send_keys("deveshdollarbird")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Password).send_keys("123456789")
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.login1).click()
        time.sleep(2)

        print("Login attempted with valid username and invalid password")

        try:
            incorrect_pwd = self.driver.find_element(AppiumBy.XPATH, self.invalid_password).text

            print("incorrect Message Captured:", incorrect_pwd)

            if "Login failed" in incorrect_pwd:
                print("Test Passed: invalid password message displayed")
            else:
                print("Test Failed: Unexpected message")

        except Exception as e:
            print("incorrect message not displayed")
            print("Exception:", e)

    def both_User_Password_Incorrect(self):
        self.driver.find_element(AppiumBy.XPATH, self.user_invalid_path1).clear()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.pwd_invalid_path1).clear()
        self.driver.find_element(AppiumBy.XPATH, self.Username).send_keys("ramyadollarbird")
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Password).send_keys("1234567")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Login).click()
        time.sleep(3)

        print("Login attempted with invalid username and invalid password")

        try:
            incorrect_user_pwd = self.driver.find_element(AppiumBy.XPATH, self.invalid_pwd_user).text

            print("incorrect Messages Captured:", incorrect_user_pwd)

            if "Login failed" in incorrect_user_pwd:
                print("Test Passed: User Not Found message displayed")
            else:
                print("Test Failed: Unexpected message")

        except Exception as e:
            print("incorrect message not displayed")
            print("Exception:", e)

    def forgot_password(self):
        self.driver.find_element(AppiumBy.XPATH, self.forgot_pwd).click()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.email1).send_keys("ramya.ay@dollarbirdtech.com")
        self.driver.find_element(AppiumBy.XPATH, self.submit).click()
        time.sleep(2)
        try:
            request_sent = self.driver.find_element(AppiumBy.XPATH, self.email_request).text

            if "Request Successfull" in request_sent:
                print("Request Sent: Email request sent successfully")
            else:
                print("Request Failed: Error message is shown")

        except Exception as e:
            print("message not displayed")
            print("Exception:", e)

        time.sleep(5)
        self.driver.find_element(AppiumBy.XPATH, self.back_btn).click()

    def password_visible(self):
        self.driver.find_element(AppiumBy.XPATH, self.eye_visible).click()
        time.sleep(2)
        self.driver.find_element(AppiumBy.XPATH, self.eye_close).click()
        time.sleep(2)

    def without_username(self):
        self.driver.find_element(AppiumBy.XPATH, self.user_invalid_path2).clear()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.pwd_invalid_path2).clear()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Password).send_keys("Welcome@123")
        time.sleep(2)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Login).click()
        time.sleep(2)

        print("Login attempted with valid password only")

        try:
            user_msg = self.driver.find_element(AppiumBy.XPATH, self.required_user).text

            print("Captured messages from screen")

            if "Please" in user_msg:
                print("Username error messages is displayed")
                print("Username Error:", user_msg)
            else:
                print("Error messages displayed but text is incorrect")
                print("Username Error:", user_msg)

        except Exception as e:
            print("Error messages not displayed")
            print("Exception:", e)

    def without_password(self):
        self.driver.find_element(AppiumBy.XPATH, self.pwd_invalid_path3).clear()
        time.sleep(1)
        self.driver.find_element(AppiumBy.XPATH, self.Username).send_keys("deveshdollarbird")
        time.sleep(1)
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, self.Login).click()
        time.sleep(2)

        print("Login attempted with valid username only")

        try:
            password_msg = self.driver.find_element(AppiumBy.XPATH, self.required_pwd).text

            print("Captured messages from screen")

            if "Please" in password_msg:
                print("Password error messages is displayed")
                print("Password Error:", password_msg)
            else:
                print("Error messages displayed but text is incorrect")
                print("Password Error:", password_msg)

        except Exception as e:
            print("Error messages not displayed")
            print("Exception:", e)
























