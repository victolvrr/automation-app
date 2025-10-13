from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage

class ReviewOrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # ---------- LOCATORS ----------
        self.review_order_title = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/enterShippingAddressTV")')
        self.review_full_name = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameTV")
        self.review_address = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/addressTV")
        self.review_city_state = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityTV")
        self.review_country_zip = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryTV")
        self.review_card_holder = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardHolderTV")
        self.review_card_number = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberTV")
        self.review_expiration_date = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateTV")
        self.review_billing_address_same = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/billingAddressTV")
        self.freight_amount = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/amountTV")
        self.product_title_review = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
        self.product_price_review = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/priceTV")
        self.total_amount_review = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalAmountTV")
        self.place_order_button = (AppiumBy.ACCESSIBILITY_ID, 'Completes the process of checkout')

    # ---------- MÉTODOS ----------
    def is_review_order_screen_displayed(self):
        return self.is_element_displayed(*self.review_order_title)

    def scroll_to_element(self, locator):
        """Rola até o elemento visível na tela."""
        try:
            resource_id = locator[1]
            self.driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView('
                f'new UiSelector().resourceId("{resource_id}"));'
            )
        except Exception:
            pass  # Evita travar caso já esteja visível

    def get_text(self, locator):
        return self.get_element_text(*locator)

    def get_price(self, locator):
        price_text = self.get_element_text(*locator)
        return float(price_text.replace('$', '').strip())

    def get_product_name(self):
        """Obtém o nome do produto na tela de review."""
        self.scroll_to_element(self.product_title_review)
        return self.get_element_text(*self.product_title_review)

    def get_product_price(self):
        """Obtém o preço do produto na tela de review."""
        self.scroll_to_element(self.product_price_review)
        return self.get_price(self.product_price_review)

    def get_total_price(self):
        """Obtém o preço total da tela de review."""
        self.scroll_to_element(self.total_amount_review)
        return self.get_price(self.total_amount_review)

    def place_order(self):
        """Finaliza o pedido."""
        self.scroll_to_element(self.place_order_button)
        self.click_element(*self.place_order_button)