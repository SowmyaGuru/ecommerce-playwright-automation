import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.products_page import ProductsPage


@pytest.mark.cart
def test_add_product_to_cart(logged_in_user):

    products_page = ProductsPage(logged_in_user)

    product_name = products_page.get_first_product_name()
    products_page.add_first_product_to_cart()

    expect(products_page.cart_badge).to_have_text("1")

    products_page.open_cart()

    cart_page = CartPage(logged_in_user)

    expect(cart_page.item_names).to_have_text(product_name)
