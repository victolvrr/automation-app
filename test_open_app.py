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
el3 = driver.find_element(AppiumBy.ACCESSIBILITY_ID, value='Increase item quantity')
el3.click()
el4 = driver.find_element(AppiumBy.ACCESSIBILITY_ID, value='Tap to add product to cart')
el4.click()
el5 = driver.find_element(AppiumBy.XPATH, '//android.widget.ImageView[@content-desc="Displays number of items in your cart"]')
el5.click()
time.sleep(1)
el6 = driver.find_element(AppiumBy.XPATH, '//android.widget.ImageView[@content-desc="Decrease item quantity"]')
el6.click()
el7 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value='Confirms products for checkout')
el7.click()
time.sleep(1)
el8 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/nameET')
el8.send_keys("UserTest")
el9 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/passwordET')
el9.send_keys("UPasswordTest")
el10 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value='Tap to login with given credentials')
el10.click()
time.sleep(1)
el11 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/fullNameET')
el11.send_keys("Victor Oliveira")
el12 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/address1ET')
el12.send_keys("Rua do Bom Jesus, 123")
el12 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/address2ET')
el12.send_keys("Rua do Apolo, 123")
el12 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/cityET')
el12.send_keys("Recife")
el13 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/stateET")')
el13.send_keys("Pernambuco")
el13 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/zipET")')
el13.send_keys("12345")
el14 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/countryET')
el14.send_keys("Brasil")
el15 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value='Saves user info for checkout')
el15.click()
el16 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/nameET")')
el16.send_keys("Victor Oliveira")
el17 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/cardNumberET')
el17.send_keys("1234 5678 9101 1121")
el18 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/expirationDateET")')
el18.send_keys("0220")
el19 = driver.find_element(by=AppiumBy.ID, value='com.saucelabs.mydemoapp.android:id/securityCodeET')
el19.send_keys("123")
el20 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value='Saves payment info and launches screen to review checkout data')
el20.click()
time.sleep(1)
el21 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value='Completes the process of checkout')
el21.click()
time.sleep(1)
el22 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value='Tap to open catalog')
el22.click()

checkout_complete_message = driver.find_element(AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")
checkout_complete_message.is_displayed()
assert "Checkout Complete" in checkout_complete_message.text

driver.quit()