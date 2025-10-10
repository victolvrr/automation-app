import pytest
import time
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage


def test_product_selection_and_login(driver):
    home_page = HomePage(driver)
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)

    # validate home
    assert home_page.get_home_page_title() == "Products"
    # validate backpack
    home_page.select_orange_backpack()

    # validate product
    assert product_page.get_product_name() == "Sauce Labs Backpack (orange)"
    time.sleep(1)
    # quantity
    product_page.decrease_quantity()
    product_page.increase_quantity()
    product_page.increase_quantity()
    # validate add to cart
    assert product_page.is_add_to_cart_enabled() is True
    # add and click cart
    product_page.add_to_cart()
    product_page.click_cart_icon()

    # validate number
    cart_count = product_page.get_cart_badge_count()
    assert cart_count >= 1, f"O carrinho deveria ter pelo menos 1 item, mas tem {cart_count}"
    # validate my cart
    assert cart_page.is_my_cart_screen_displayed()
    assert cart_page.get_my_cart_title() == "My Cart"
    # capture names
    product_name = cart_page.get_product_name()
    product_price = cart_page.get_product_price()
    product_quantity = cart_page.get_product_quantity()
    total_price = cart_page.get_total_price()
    # validate data
    assert product_name == "Sauce Labs Backpack (orange)"
    assert total_price == round(product_price * product_quantity, 2), \
        f"Total esperado {product_price * product_quantity}, mas obtido {total_price}"
    # click proceed
    cart_page.proceed_to_checkout()

    # validate login
    assert login_page.is_login_screen_displayed()
    assert login_page.get_login_title() == "Login"
    # tentar login sem preencher nada
    login_page.click_login_button()
    assert login_page.is_username_error_displayed(), "Erro de username não exibido"
    # preencher apenas username
    login_page.fill_username("bod@example.com")
    login_page.click_first_username_item()
    # clicar no item para auto completar (se necessário)
    login_page.click_first_username_item()
    # tentar login só com username
    login_page.click_login_button()