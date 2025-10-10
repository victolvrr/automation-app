from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CartPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.my_cart_title = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/productTV")')
        self.product_name = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
        self.product_price = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/priceTV")
        self.product_quantity = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noTV")
        self.total_items = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/itemsTV")')
        self.total_price = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalPriceTV")
        self.proceed_to_checkout_button = (AppiumBy.ACCESSIBILITY_ID, "Confirms products for checkout")
    
    def is_my_cart_screen_displayed(self):
        """Verify My Cart screen is displayed"""
        return self.is_element_displayed(*self.my_cart_title)
    
    def get_my_cart_title(self):
        """Get the My Cart title"""
        return self.get_element_text(*self.my_cart_title)
    
    def get_product_name(self):
        """Get product name in cart"""
        return self.get_element_text(*self.product_name)
    
    def get_product_price(self):
        """Get product unit price"""
        price_text = self.get_element_text(*self.product_price)
        return float(price_text.replace('$', ''))
    
    def get_product_quantity(self):
        """Get product quantity"""
        return int(self.get_element_text(*self.product_quantity))
    
    def get_total_items_text(self):
        """Get the 'Total: x Items' text"""
        return self.get_element_text(*self.total_items)
    
    def get_total_price(self):
        """Get total purchase price"""
        price_text = self.get_element_text(*self.total_price)
        return float(price_text.replace('$', ''))
    
    def proceed_to_checkout(self):
        """Click Proceed to Checkout button"""
        self.click_element(*self.proceed_to_checkout_button)