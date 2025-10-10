from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, by, locator):
        """Wait for and return an element"""
        return self.wait.until(EC.presence_of_element_located((by, locator)))
    
    def find_elements(self, by, locator):
        """Wait for and return multiple elements"""
        self.wait.until(EC.presence_of_element_located((by, locator)))
        return self.driver.find_elements(by, locator)
    
    def click_element(self, by, locator):
        """Wait for element and click it"""
        element = self.wait.until(EC.element_to_be_clickable((by, locator)))
        element.click()
    
    def send_keys_to_element(self, by, locator, text):
        """Wait for element and send keys to it"""
        element = self.find_element(by, locator)
        element.clear()
        element.send_keys(text)
    
    def get_element_text(self, by, locator):
        """Get text from an element"""
        return self.find_element(by, locator).text
    
    def is_element_displayed(self, by, locator):
        """Check if element is displayed"""
        try:
            return self.find_element(by, locator).is_displayed()
        except:
            return False
    
    def is_element_enabled(self, by, locator):
        """Check if element is enabled"""
        try:
            return self.find_element(by, locator).is_enabled()
        except:
            return False
    
    def get_element_attribute(self, by, locator, attribute):
        """Get attribute value from an element"""
        return self.find_element(by, locator).get_attribute(attribute)