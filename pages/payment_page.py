from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage

class PaymentPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.payment_title = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/enterPaymentTitleTV")')
        self.card_holder_name_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
        self.card_number_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
        self.expiration_date_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
        self.security_code_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeET")
        self.billing_checkbox = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/billingAddressCB")
        self.review_order_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")
        # Error locators
        self.card_holder_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameErrorIV")
        self.card_number_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberErrorIV")
        self.expiration_date_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateIV")
        self.security_code_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeIV")

    # ---------------- ACTIONS ----------------
    def is_payment_screen_displayed(self):
        return self.is_element_displayed(*self.payment_title)

    def enter_card_holder_name(self, name):
        self.send_keys_to_element(*self.card_holder_name_field, text=name)

    def enter_card_number(self, number):
        self.send_keys_to_element(*self.card_number_field, text=number)

    def enter_expiration_date(self, date):
        self.send_keys_to_element(*self.expiration_date_field, text=date)

    def enter_security_code(self, code):
        self.send_keys_to_element(*self.security_code_field, text=code)

    def is_billing_checkbox_selected(self):
        checkbox_value = self.get_element_attribute(*self.billing_checkbox, "checked")
        return str(checkbox_value).lower() == "true"

    def toggle_billing_checkbox(self):
        self.click_element(*self.billing_checkbox)

    def click_review_order(self):
        self.click_element(*self.review_order_button)

    # ---------------- ERRORS ----------------
    def get_card_holder_error(self):
        try:
            return self.get_element_attribute(*self.card_holder_error, "content-desc")
        except TimeoutException:
            return None

    def get_card_number_error(self):
        try:
            return self.get_element_attribute(*self.card_number_error, "content-desc")
        except TimeoutException:
            return None

    def get_expiration_date_error(self):
        try:
            return self.get_element_attribute(*self.expiration_date_error, "content-desc")
        except TimeoutException:
            return None

    def get_security_code_error(self):
        try:
            return self.get_element_attribute(*self.security_code_error, "content-desc")
        except TimeoutException:
            return None

    # ---------------- UTIL ----------------
    def fill_payment_form(self, card_holder, card_number, expiration_date, security_code):
        self.enter_card_holder_name(card_holder)
        self.enter_card_number(card_number)
        self.enter_expiration_date(expiration_date)
        self.enter_security_code(security_code)
