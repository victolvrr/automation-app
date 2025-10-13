from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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
        self.toast_locator = (AppiumBy.XPATH, "//android.widget.Toast")
        self.short_wait = WebDriverWait(self.driver, 3)

    def is_login_screen_displayed(self):
        return self.is_element_displayed(*self.login_title)

    def click_login_button(self):
        self.click_element(*self.login_button)

    def fill_username(self, username):
        el = self.find_element(*self.username_field)
        el.clear()
        el.send_keys(username)

    def click_first_username_item(self):
        self.click_element(*self.username_item)

    def _check_toast_for_keyword(self, keywords):
        try:
            toast = self.short_wait.until(EC.presence_of_element_located(self.toast_locator))
            text = toast.get_attribute("name") or toast.text or ""
            text = text.lower()
            return any(k in text for k in keywords)
        except:
            return False

    def is_username_error_displayed(self):
        try:
            if self.is_element_displayed(*self.username_error):
                return True
        except:
            pass
        return self._check_toast_for_keyword(["user", "username", "usuário", "nome"])

    def is_password_error_displayed(self):
        try:
            if self.is_element_displayed(*self.password_error):
                return True
        except:
            pass
        return self._check_toast_for_keyword(["password", "senha"])
