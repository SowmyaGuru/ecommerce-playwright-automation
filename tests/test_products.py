import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.json_reader import read_json


login_data = read_json("login_data.json")


@pytest.fixture
def logged_in_user(page: Page):

    login_page = LoginPage(page)
    valid_user = login_data["valid_login"]

    login_page.navigate()
    login_page.login(
        valid_user["username"],
        valid_user["password"]
    )

    return page


@pytest.mark.products
def test_products_page_visible(logged_in_user):

    products_page = ProductsPage(logged_in_user)

    expect(products_page.page_title).to_be_visible()


@pytest.mark.products
def test_product_count(logged_in_user):

    products_page = ProductsPage(logged_in_user)

    expect(products_page.product_items).to_have_count(6)

    assert products_page.get_product_count() == 6


@pytest.mark.products
def test_product_names(logged_in_user):

    products_page = ProductsPage(logged_in_user)

    product_names = products_page.get_product_names()

    assert "Sauce Labs Backpack" in product_names


@pytest.mark.products
def test_product_prices(logged_in_user):

    products_page = ProductsPage(logged_in_user)


    expect(products_page.product_items).to_have_count(6)
    product_prices = products_page.get_product_prices()
    assert len(product_prices) == 6

@pytest.mark.products
def test_sort_price_low_to_high(logged_in_user):

    products_page = ProductsPage(logged_in_user)

    expect(products_page.product_items).to_have_count(6)

    products_page.select_sort_option("Price (low to high)")

    actual_prices = products_page.get_product_prices()

    prices = [
        float(price.replace("$", ""))
        for price in actual_prices
    ]

    assert prices == sorted(prices)

@pytest.mark.products
def test_sort_price_high_to_low(logged_in_user):

    products_page = ProductsPage(logged_in_user)

    expect(products_page.product_items).to_have_count(6)

    products_page.select_sort_option("Price (high to low)")

    actual_prices = products_page.get_product_prices()

    prices = [
        float(price.replace("$", ""))
        for price in actual_prices
    ]

    assert prices == sorted(prices, reverse=True)