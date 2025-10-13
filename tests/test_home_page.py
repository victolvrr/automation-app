import pytest
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage
from pages.review_order_page import ReviewOrderPage
from pages.checkout_complete_page import CheckoutCompletePage

def test_full_purchase_flow(driver, test_data):
    # --- INIT PAGES ---
    home_page = HomePage(driver)
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)
    payment_page = PaymentPage(driver)
    review_page = ReviewOrderPage(driver)
    checkout_complete_page = CheckoutCompletePage(driver)

    # --- HOME ---
    assert home_page.get_home_page_title() == "Products", "Home page não exibida"
    home_page.select_orange_backpack()

    # --- PRODUCT PAGE ---
    assert product_page.is_product_screen_displayed(), "Tela do produto não abriu"
    product_name = product_page.get_product_name()
    assert product_name == "Sauce Labs Backpack (orange)", f"Produto incorreto: {product_name}"
    product_page.set_quantity_flow()
    assert product_page.is_add_to_cart_enabled(), "Botão Add to Cart não habilitado"
    product_page.add_to_cart()
    product_page.click_cart_icon()

    # --- CART PAGE ---
    assert cart_page.is_my_cart_screen_displayed(), "Tela My Cart não exibida"
    cart_page.proceed_to_checkout()

    # --- LOGIN PAGE ---
    assert login_page.is_login_screen_displayed(), "Tela de login não exibida"
    login_page.click_login_button()
    assert login_page.is_username_error_displayed(), "Erro de username não exibido"
    login_page.fill_username(test_data["login"]["username"])
    login_page.click_login_button()
    assert login_page.is_password_error_displayed(), "Erro de senha não exibido"
    login_page.click_first_username_item()
    login_page.click_login_button()

    # --- CHECKOUT PAGE ---
    assert checkout_page.is_checkout_screen_displayed(), "Tela de checkout não exibida"
    assert checkout_page.get_checkout_title() == "Checkout", "Título do checkout incorreto"
    checkout_page.click_to_payment()
    assert checkout_page.get_full_name_error() is not None, "Erro de full name esperado"
    assert checkout_page.get_address_line_1_error() is not None, "Erro de address1 esperado"

    checkout_data = test_data["checkout"]
    checkout_page.fill_shipping_form(
        full_name=checkout_data["full_name"],
        address1=checkout_data["address_line_1"],
        address2=checkout_data["address_line_2"],
        city=checkout_data["city"],
        state=checkout_data["state"],
        zip_code=checkout_data["zip_code"],
        country=checkout_data["country"]
    )
    checkout_page.click_to_payment()

    # --- PAYMENT PAGE ---
    assert payment_page.is_payment_screen_displayed(), "Tela de pagamento não exibida"
    payment_page.click_review_order()

    # Valida erros de campos obrigatórios
    assert payment_page.get_card_holder_error() is not None, "Erro de card holder esperado"
    assert payment_page.get_card_number_error() is not None, "Erro de card number esperado"
    assert payment_page.get_expiration_date_error() is not None, "Erro de expiration date esperado"
    assert payment_page.get_security_code_error() is not None, "Erro de security code esperado"

    payment_data = test_data["payment"]
    payment_page.fill_payment_form(
        card_holder=payment_data["card_holder"],
        card_number=payment_data["card_number"],
        expiration_date=payment_data["expiration_date"],
        security_code=payment_data["security_code"]
    )

    if not payment_page.is_billing_checkbox_selected():
        payment_page.toggle_billing_checkbox()

    payment_page.click_review_order()

    # --- REVIEW ORDER PAGE ---
    assert review_page.is_review_order_screen_displayed(), "Tela Review Order não exibida"
    assert review_page.get_product_name() == "Sauce Labs Backpack (orange)", "Produto incorreto na tela de review"
    assert review_page.get_total_price() > 0, "Preço total inválido"

    # Finaliza pedido
    review_page.place_order()

    # --- CHECKOUT COMPLETE PAGE ---
    assert checkout_complete_page.is_checkout_complete_screen_displayed(), "Tela Checkout Complete não exibida"
    assert "Thank you" in checkout_complete_page.get_order_message(), "Mensagem de confirmação incorreta"
    checkout_complete_page.continue_shopping()

    driver.quit()