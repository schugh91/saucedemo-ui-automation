from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_sort_list = page.locator("[data-test=\"product-sort-container\"]")
        self.add_product_button = page.get_by_role("button", name="Add to cart")
        self.cart_item = page.locator("[data-test=\"shopping-cart-link\"]")


    def product_sort(self, option):
        self.product_sort_list.select_option(option)

    def add_product(self, item_number) -> None:
        self.add_product_button.nth(item_number).click()

    def cart_button(self):
        self.cart_item.click()