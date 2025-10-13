from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(self.driver, 10)

        self.checkout_title_id = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/checkoutTitleTV")
        self.checkout_title_ui = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/checkoutTitleTV")')
        self.full_name_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
        self.address_line_1_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
        self.address_line_2_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address2ET")
        self.city_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityET")
        self.state_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/stateET")
        self.zip_code_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipET")
        self.country_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryET")
        self.to_payment_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")

        # Error locators
        self.full_name_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameErrorIV")
        self.address_line_1_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ErrorIV")
        self.city_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityIV")
        self.zip_code_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipIV")
        self.country_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryIV")

    # ----- screen checks -----
    def is_checkout_screen_displayed(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.checkout_title_id)).is_displayed()
        except:
            try:
                return self.is_element_displayed(*self.checkout_title_ui)
            except:
                return False

    def get_checkout_title(self):
        try:
            return self.get_element_text(*self.checkout_title_id)
        except:
            try:
                return self.get_element_text(*self.checkout_title_ui)
            except:
                return ""

    # ----- helpers -----
    def _enter_text(self, locator, text):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        try:
            el.clear()
        except:
            pass
        el.send_keys(text)

    # ----- field setters -----
    def enter_full_name(self, name):
        self._enter_text(self.full_name_field, name)

    def enter_address_line_1(self, address):
        self._enter_text(self.address_line_1_field, address)

    def enter_address_line_2(self, address):
        self._enter_text(self.address_line_2_field, address)

    def enter_city(self, city):
        self._enter_text(self.city_field, city)

    def enter_state(self, state):
        self._enter_text(self.state_field, state)

    def enter_zip_code(self, zip_code):
        self._enter_text(self.zip_code_field, zip_code)

    def enter_country(self, country):
        try:
            self._enter_text(self.country_field, country)
        except:
            self._enter_text(self.state_field, country)

    def click_to_payment(self):
        self.wait.until(EC.element_to_be_clickable(self.to_payment_button)).click()

    # ----- error checks -----
    def _is_error_displayed(self, locator):
        try:
            return self.is_element_displayed(*locator)
        except:
            return False

    def is_full_name_error_displayed(self):
        return self._is_error_displayed(self.full_name_error)

    def is_address_line_1_error_displayed(self):
        return self._is_error_displayed(self.address_line_1_error)

    def is_city_error_displayed(self):
        return self._is_error_displayed(self.city_error)

    def is_zip_code_error_displayed(self):
        return self._is_error_displayed(self.zip_code_error)

    def is_country_error_displayed(self):
        return self._is_error_displayed(self.country_error)

    def get_full_name_error(self):
        try:
            return self.get_element_text(*self.full_name_error)
        except:
            return ""

    def get_address_line_1_error(self):
        try:
            return self.get_element_text(*self.address_line_1_error)
        except:
            return ""

    # ----- fill form (robusto) -----
    def fill_shipping_form(self, full_name="", address1="", city="", zip_code="",
                           country="", address2="", state=""):
        if full_name:
            self.enter_full_name(full_name)
        if address1:
            self.enter_address_line_1(address1)
        if address2:
            self.enter_address_line_2(address2)
        if city:
            self.enter_city(city)
        if state:
            self.enter_state(state)
        if zip_code:
            self.enter_zip_code(zip_code)
        if country:
            self.enter_country(country)
