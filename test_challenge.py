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
    "appium:appWaitDuration": 30000
})

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
time.sleep(4)

# Data
product_expected_title = "Sauce Labs Backpack (orange)"
login_username = "username"
login_password = "123"
shipping_full_name = "Victor Oliveira"
shipping_address1 = "Rua do Bom Jesus, 123"
shipping_address2 = "Rua do Apolo, 123"
shipping_city = "Recife"
shipping_state = "Pernambuco"
shipping_zip = "12345"
shipping_country = "Brasil"
payment_card_name = "Victor Oliveira"
payment_card_number = "1234 5678 9101 1121"
payment_expiration_date = "0220"
payment_security_code = "123"
expected_total_price_cart = "$ 59.98"
expected_total_items_cart = 2
expected_review_city_state = "Recife, Pernambuco"
expected_review_country_zip = "Brasil, 12345"
expected_review_exp_date = "Exp: 02/20"
expected_review_billing_address_msg = "Billing address is the same as shipping address"

# Locators
product_backpack_orange = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/productIV").instance(2)')
product_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
quantity_display = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noTV")
minus_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/minusIV")
plus_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/plusIV")
add_to_cart_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartBt")
cart_count = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartTV")
cart_icon = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartIV")
my_cart_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
product_name_cart = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
total_price_cart = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalPriceTV")
items_count_cart = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/itemsTV")
proceed_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartBt")
login_username_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
login_password_field = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
login_button = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/loginBtn")
username_error_icon = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/usernameErrorIV")
password_error_icon = (AppiumBy.ACCESSIBILITY_ID, "Indicates error")
username_suggestion = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/username1TV")
checkout_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/checkoutTitleTV")
shipping_address_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/enterShippingAddressTV")
full_name_field = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/fullNameET")')
address1_field = (AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/address1ET')
address2_field = (AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/address2ET')
city_field = (AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/cityET')
state_field = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/stateET")')
zip_code_field = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/zipET")')
country_field = (AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/countryET')
save_shipping_button = (AppiumBy.ACCESSIBILITY_ID, 'Saves user info for checkout')
full_name_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameErrorIV")
full_name_error2 = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameErrorIV")
card_number_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberErrorIV")
expiration_date_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateIV")
security_code_error = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeIV")
enter_payment_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/enterPaymentTitleTV")
enter_payment_method_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/enterPaymentMethodTV")
card_name_field = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/nameET")')
card_number_field = (AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/cardNumberET')
expiration_date_field = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/expirationDateET")')
security_code_field = (AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/securityCodeET')
save_payment_button = (AppiumBy.ACCESSIBILITY_ID, 'Saves payment info and launches screen to review checkout data')
billing_address_checkbox = (AppiumBy.ACCESSIBILITY_ID, 'Select if User billing address and shipping address are same')
review_deliver_address_text = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Deliver Address")')
review_payment_method_text = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Payment Method")')
review_full_name = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameTV")
review_address = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/addressTV")
review_city_state = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityTV")
review_country_zip = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryTV")
review_card_holder = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardHolderTV")
review_card_number = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberTV")
review_expiration_date = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateTV")
review_billing_address_same = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/billingAddressTV")
freight_amount = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/amountTV")
product_title_review = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
product_price_review = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/priceTV")
total_amount_review = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalAmountTV")
place_order_button = (AppiumBy.ACCESSIBILITY_ID, 'Completes the process of checkout')
order_confirmation_title = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")
order_message = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/thankYouTV")

# Backpack Orange
driver.find_element(*product_backpack_orange).click()
time.sleep(1)
actual_title = driver.find_element(*product_title).text
expected_title = product_expected_title
assert actual_title == expected_title, f"Expected title to be '{expected_title}', but found '{actual_title}'"

# Validate Minus
before_minus = int(driver.find_element(*quantity_display).text)

# Diminuir um
driver.find_element(*minus_button).click()
time.sleep(1)

after_minus = int(driver.find_element(*quantity_display).text)
assert before_minus - after_minus == 1

# Validate Button
add_cart = driver.find_element(*add_to_cart_button)
assert not add_cart.is_enabled(), "Desativado"

# Validate Plus
before_plus = int(driver.find_element(*quantity_display).text)

# Aumentar um
driver.find_element(*plus_button).click()
time.sleep(1)

after_plus = int(driver.find_element(*quantity_display).text)
assert after_plus - before_plus == 1

# Validate Button
add_cart = driver.find_element(*add_to_cart_button)
assert add_cart.is_enabled()

# Aumentar mais um
driver.find_element(*plus_button).click()
time.sleep(1)

# Adicionar ao carrinho
driver.find_element(*add_to_cart_button).click()
time.sleep(1)

# Validate cart
cart_current_value = int(driver.find_element(*cart_count).text)
assert cart_current_value == expected_total_items_cart, f"O valor do carrinho está incorreto. Esperado: {expected_total_items_cart}, Obtido: {cart_current_value}"

# Click on Cart Button
driver.find_element(*cart_icon).click()
time.sleep(1)

# Validate Page My Cart
assert driver.find_element(*my_cart_title).is_displayed()

# Validate Product
assert driver.find_element(*product_name_cart).is_displayed()

# Validate Price
assert driver.find_element(*total_price_cart).is_displayed()

# Validate Total Items
total_text = driver.find_element(*items_count_cart).text
total_items = int(total_text.split()[0])
assert total_items == expected_total_items_cart

# Validate Total Price
assert driver.find_element(*total_price_cart).text == expected_total_price_cart

# Click On Proceed
driver.find_element(*proceed_button).click()
time.sleep(1)

# Validate Page My Cart (Login Page)
assert driver.find_element(*login_username_field).is_displayed()

# Click Login Without Username and Password
driver.find_element(*login_button).click()
time.sleep(1)

# Validate the Error
assert driver.find_element(*username_error_icon).is_displayed()

# Click Login Without Password
driver.find_element(*login_username_field).send_keys(login_username)
driver.find_element(*login_button).click()
time.sleep(1)
driver.find_element(*login_username_field).clear()

# Validate the Error of Password
assert driver.find_element(*password_error_icon).is_displayed()

# Click Password Without Login
driver.find_element(*login_password_field).send_keys(login_password)
driver.find_element(*login_button).click()
time.sleep(1)

# Click Username @example.com
driver.find_element(*username_suggestion).click()

# Click Login
driver.find_element(*login_button).click()
time.sleep(1)

# Validate Checkout
assert driver.find_element(*checkout_title).is_displayed()

# Validate Shipping
assert driver.find_element(*shipping_address_title).is_displayed()
time.sleep(1)

# Enter Informations
driver.find_element(*full_name_field).send_keys(shipping_full_name)
driver.find_element(*address1_field).send_keys(shipping_address1)
driver.find_element(*address2_field).send_keys(shipping_address2)
driver.find_element(*city_field).send_keys(shipping_city)
driver.find_element(*state_field).send_keys(shipping_state)
driver.find_element(*zip_code_field).send_keys(shipping_zip)
driver.find_element(*country_field).send_keys(shipping_country)

# Click Payment
driver.find_element(*save_shipping_button).click()
time.sleep(1)

# Plus: Validate Requireds (for payment fields, after clicking next without filling)
driver.find_element(*save_payment_button).click()
time.sleep(1)
assert driver.find_element(*full_name_error).is_displayed()
assert driver.find_element(*card_number_error).is_displayed()
assert driver.find_element(*expiration_date_error).is_displayed()
assert driver.find_element(*security_code_error).is_displayed()

# Validate Checkout Payment
assert driver.find_element(*enter_payment_title).is_displayed()

# Validate Payment
assert driver.find_element(*enter_payment_method_title).is_displayed()

# Enter Informations Payment
driver.find_element(*card_name_field).send_keys(payment_card_name)
driver.find_element(*card_number_field).send_keys(payment_card_number)
driver.find_element(*expiration_date_field).send_keys(payment_expiration_date)
driver.find_element(*security_code_field).send_keys(payment_security_code)

# Plus: Validate Requireds Correct
assert driver.find_element(*card_name_field).is_displayed()
assert driver.find_element(*card_number_field).is_displayed()
assert driver.find_element(*expiration_date_field).is_displayed()
assert driver.find_element(*security_code_field).is_displayed()

# Plus: Uncheck the Checkbox and validate
driver.find_element(*billing_address_checkbox).click()
time.sleep(1)
size = driver.get_window_size()
screen_width = size['width']
screen_height = size['height']
driver.execute_script("mobile: scrollGesture", {
    "left": 0,
    "top": screen_height * 0.3,
    "width": screen_width,
    "height": screen_height * 0.5,
    "direction": "down",
    "percent": 1.0
})
time.sleep(1)
assert driver.find_element(*full_name_field).is_displayed()
assert driver.find_element(*address1_field).is_displayed()
assert driver.find_element(*address2_field).is_displayed()
assert driver.find_element(*city_field).is_displayed()
assert driver.find_element(*state_field).is_displayed()
assert driver.find_element(*zip_code_field).is_displayed()
assert driver.find_element(*country_field).is_displayed()

# Click Review Order
driver.find_element(*save_payment_button).click()
time.sleep(1)

# Validate errors for billing address if left empty after unchecking
assert driver.find_element(*full_name_error2).is_displayed()
assert driver.find_element(*address1_field).is_displayed()
assert driver.find_element(*city_field).is_displayed()
assert driver.find_element(*zip_code_field).is_displayed()
assert driver.find_element(*country_field).is_displayed()

# Re-enter billing information
driver.find_element(*full_name_field).send_keys(shipping_full_name)
driver.find_element(*address1_field).send_keys(shipping_address1)
driver.find_element(*address2_field).send_keys(shipping_address2)
driver.find_element(*city_field).send_keys(shipping_city)
driver.find_element(*state_field).send_keys(shipping_state)
driver.find_element(*zip_code_field).send_keys(shipping_zip)
driver.find_element(*country_field).send_keys(shipping_country)

# Re-check the checkbox and click Review Order
driver.find_element(*billing_address_checkbox).click()
driver.find_element(*save_payment_button).click()
time.sleep(1)

# Validate Checkout and Review Order
assert driver.find_element(*checkout_title).is_displayed()
assert driver.find_element(*shipping_address_title).is_displayed()

# Validate Deliver Address and Payment Method
assert driver.find_element(*review_deliver_address_text).is_displayed()
assert driver.find_element(*review_payment_method_text).is_displayed()
assert driver.find_element(*review_full_name).text == shipping_full_name
assert driver.find_element(*review_address).text == shipping_address1
assert driver.find_element(*review_city_state).text == expected_review_city_state
assert driver.find_element(*review_country_zip).text == expected_review_country_zip
time.sleep(1)

# Validate Payment Method
assert driver.find_element(*review_card_holder).text == payment_card_name
assert driver.find_element(*review_card_number).text == payment_card_number.replace(" ", "")

# Scrolling to find expiration date and freight elements
exp_id = review_expiration_date[1]
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().resourceId("{exp_id}"));')

assert driver.find_element(*review_expiration_date).text == expected_review_exp_date
assert driver.find_element(*review_billing_address_same).text == expected_review_billing_address_msg
freight_element = driver.find_element(*freight_amount)

title_id = product_title_review[1]
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiScrollable(new UiSelector().scrollable(true).instance(0))'f'.scrollIntoView(new UiSelector().resourceId("{title_id}").instance(0));')

# Validate Product
assert driver.find_element(*product_title_review).is_displayed()

# Validate Price
assert driver.find_element(*total_amount_review).is_displayed()

# Items
price_elements = driver.find_elements(*product_price_review)
total_element = driver.find_element(*total_amount_review)

# Convert Float
prices = [float(el.text.replace("$", "").strip()) for el in price_elements]
freight = float(freight_element.text.replace("$", "").strip())
total = float(total_element.text.replace("$", "").strip())

# Items + Value
expected_total = round(sum(prices) * expected_total_items_cart + freight, 2)

# Validate Total
assert total == expected_total, f"Valor total incorreto! Esperado: {expected_total}, Obtido: {total}"

# Click Place Order
driver.find_element(*place_order_button).click()
time.sleep(1)

# Validate Check (Order Confirmation)
assert driver.find_element(*order_confirmation_title).is_displayed()
assert driver.find_element(*order_message).is_displayed()

driver.quit()