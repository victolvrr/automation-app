import time
from appium import webdriver
from appium.options.common.base import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy

options = AppiumOptions()
options.load_capabilities({
	"platformName": "Android",
	"appium:deviceName": "emulator-5554",
	"appium:automationName": "UiAutomator2",
	"appium:appPackage": "com.saucelabs.mydemoapp.android",
	"appium:ensureWebviewsHavePages": True,
	"appium:nativeWebScreenshot": True,
	"appium:newCommandTimeout": 3600,
	"appium:connectHardwareKeyboard": True,
    "appium:appWaitActivity": "com.saucelabs.mydemoapp.android.view.activities.MainActivity",
    "appium:appWaitDuration": 30000  # opcional, tempo de espera em ms (30s)
})

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
time.sleep(4)

el1 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/productIV").instance(0)')
el1.click()
time.sleep(1)
el2 = driver.find_element(AppiumBy.XPATH, '//android.widget.ImageView[@content-desc="Green color"]')
el2.click()
time.sleep(1)
el3 = driver.find_element(AppiumBy.ACCESSIBILITY_ID, value='Tap to add product to cart')
el3.click()
el4 = driver.find_element(AppiumBy.XPATH, '//android.widget.ImageView[@content-desc="Displays number of items in your cart"]')
el4.click()
time.sleep(1)
el5 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value='Confirms products for checkout')
el5.click()
time.sleep(1)