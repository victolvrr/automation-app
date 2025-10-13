from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException

class ProductPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.product_name_id = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
        self.add_to_cart_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartBt")
        self.cart_icon = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartIV")
        self.decrease_qty_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/minusIV")
        self.increase_qty_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/plusIV")
        self.cart_badge_count = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartTV")

    def get_product_name(self):
        return self.get_element_text(*self.product_name_id)

    def is_product_screen_displayed(self):
        """Verifica se a tela do produto está exibida, esperando pelo nome do produto."""
        try:
            self.wait_for_visibility_of_element(*self.product_name_id)
            print("Produto encontrado.")
            return True
        except TimeoutException:
            print("Produto NÃO encontrado (TimeoutException).")
            return False
        except Exception as e:
            print(f"Ocorreu um erro ao verificar a tela do produto: {e}")
            return False

    def is_add_to_cart_enabled(self):
        return self.is_element_displayed(*self.add_to_cart_button)

    def add_to_cart(self):
        self.click_element(*self.add_to_cart_button)

    def click_cart_icon(self):
        self.click_element(*self.cart_icon)

    def increase_quantity(self):
        self.click_element(*self.increase_qty_button)

    def decrease_quantity(self):
        self.click_element(*self.decrease_qty_button)

    def set_quantity_flow(self):
        self.decrease_quantity()
        self.increase_quantity()
        self.increase_quantity()

