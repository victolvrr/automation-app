from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.product_name = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
        self.decrease_button = (AppiumBy.ACCESSIBILITY_ID, "Decrease item quantity")
        self.increase_button = (AppiumBy.ACCESSIBILITY_ID, "Increase item quantity")
        self.quantity_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noTV")
        self.add_to_cart_button = (AppiumBy.ACCESSIBILITY_ID, "Tap to add product to cart")
        self.cart_icon = (AppiumBy.ACCESSIBILITY_ID, "Displays number of items in your cart")
        self.cart_badge = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cartTV")')

    def get_product_name(self):
        """Aguarda o nome do produto aparecer e retorna o texto"""
        element = self.wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
            )
        )
        return element.text

    def get_quantity(self):
        """Retorna a quantidade atual"""
        return int(self.get_element_text(*self.quantity_field))

    def decrease_quantity(self):
        """Diminui a quantidade"""
        self.click_element(*self.decrease_button)

    def increase_quantity(self):
        """Aumenta a quantidade"""
        self.click_element(*self.increase_button)

    def is_add_to_cart_enabled(self):
        """Verifica se o botão Add to Cart está habilitado"""
        return self.is_element_enabled(*self.add_to_cart_button)

    def add_to_cart(self):
        """Clica no botão Add to Cart"""
        self.click_element(*self.add_to_cart_button)

    def get_cart_badge_count(self):
        """Retorna o número mostrado no ícone do carrinho"""
        return int(self.get_element_text(*self.cart_badge))

    def click_cart_icon(self):
        """Abre o carrinho"""
        self.click_element(*self.cart_icon)
