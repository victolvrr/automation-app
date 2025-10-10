from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.login_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/loginTV")
        self.username_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
        self.password_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
        self.login_button = (AppiumBy.ACCESSIBILITY_ID, "Tap to login with given credentials")
        self.username_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/usernameErrorIV")
        self.password_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordErrorIV")
        self.username_item = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/username1TV")

    def is_login_screen_displayed(self):
        return self.is_element_displayed(*self.login_title)

    def get_login_title(self):
        return self.get_element_text(*self.login_title)

    def click_login_button(self):
        self.click_element(*self.login_button)

    def is_username_error_displayed(self):
        return self.is_element_displayed(*self.username_error)

    def is_password_error_displayed(self):
        return self.is_element_displayed(*self.password_error)

    def click_first_username_item(self):
        self.click_element(*self.username_item)

    def fill_username(self, username):
        self.send_keys_to_element(*self.username_field, text=username)

