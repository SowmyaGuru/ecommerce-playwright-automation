from playwright.sync_api import Page

class ProductsPage:

    def __init__(self,page:Page):
        self.page = page

        self.page_title = page.get_by_text("Products",exact=True)
        self.product_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = page.get_by_role("combobox")
        self.cart_link = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def get_product_count(self):
        return self.product_items.count()

    def get_product_names(self):
        return self.product_names.all_text_contents()

    def get_product_prices(self):
        return self.product_prices.all_text_contents()

    def select_sort_option(self, option):
        self.sort_dropdown.select_option(label=option)

    def get_first_product_name(self):
        return self.product_names.first.inner_text()

    def add_first_product_to_cart(self):
        self.product_items.first.get_by_role("button", name="Add to cart").click()

    def open_cart(self):
        self.cart_link.click()


