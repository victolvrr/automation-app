from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy

class HomePage(BasePage):
    class Locators:
        product_title_id = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
        orange_backpack_xpath = '(//android.widget.ImageView[@content-desc="Product Image"])[3]'

    def __init__(self, driver):
        super().__init__(driver)

    def get_home_page_title(self):
        return self.get_element_text(*self.Locators.product_title_id)

    def select_orange_backpack(self):
        self.click_element(AppiumBy.XPATH, self.Locators.orange_backpack_xpath)
