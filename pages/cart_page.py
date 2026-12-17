from playwright.sync_api import Page

class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.cart_items = page.locator(".cart_item")
        self.item_names = page.locator(".inventory_item_name")
