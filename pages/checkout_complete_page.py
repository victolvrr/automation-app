from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutCompletePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # ---------- LOCATORS ----------
        self.checkout_complete_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")
        self.order_message = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/thankYouTV")
        self.continue_shopping_button = (AppiumBy.ACCESSIBILITY_ID, "Tap to open catalog")

    # ---------- MÉTODOS ----------
    def is_checkout_complete_screen_displayed(self):
        """Verifica se a tela de checkout completo está visível."""
        return self.is_element_displayed(*self.checkout_complete_title)

    def get_checkout_complete_title(self):
        """Obtém o título de conclusão do checkout."""
        return self.get_element_text(*self.checkout_complete_title)

    def get_order_message(self):
        """Obtém a mensagem de agradecimento da tela."""
        return self.get_element_text(*self.order_message)

    def continue_shopping(self):
        """Clica no botão 'Continue Shopping'."""
        self.click_element(*self.continue_shopping_button)
