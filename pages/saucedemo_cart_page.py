from playwright.sync_api import Page

class SauceDemoCart:
    def __init__(self, page):
        self.page = page
        self.remove_item = page.get_by_role("button", name="Remove")
        self.checkout_item = page.get_by_role("button", name="Checkout")
        self.first_name = page.get_by_placeholder("First Name")
        self.last_name = page.get_by_placeholder("Last Name")
        self.zip_code = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.finish_button = page.get_by_role("button", name="Finish")


    def remove_product_from_cart(self):
        self.remove_item.click()


    def click_checkout(self):
        self.checkout_item.click()

    def fill_cart_details(self, first_name, last_name, zip_code):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.zip_code.fill(zip_code)
        self.continue_button.click()


    def click_finish(self):
        self.finish_button.click()