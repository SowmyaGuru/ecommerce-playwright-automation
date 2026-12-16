from playwright.sync_api import Page

class ProductsPage:

    def __init__(self,page:Page):
        self.page = page

        self.page_title = page.get_by_text("Products",exact=True)
        self.product_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = page.get_by_role("combobox")

    def get_product_count(self):
        return self.product_items.count()

    def get_product_names(self):
        return self.product_names.all_text_contents()

    def get_product_prices(self):
        return self.product_prices.all_text_contents()

    def select_sort_option(self, option):
        self.sort_dropdown.select_option(label=option)


