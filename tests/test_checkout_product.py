from playwright.sync_api import Page, expect
from pages.saucedemo_cart_page import SauceDemoCart

def test_checkout_product(page: Page, logged_in_user, add_product_to_cart) -> None:
    cart_page = SauceDemoCart(page)
    expect(page.locator("[data-test=\"cart-list\"]")).to_be_visible()
    cart_page.click_checkout()
    expect(page.get_by_text("Checkout: Your Information")).to_be_visible()
    cart_page.fill_cart_details("Surabhi", "Chugh", "NW9 7FX")
    expect(page.locator("[data-test=\"payment-info-label\"]")).to_be_visible()
    cart_page.click_finish()
    expect(page.get_by_text("Checkout: Complete!")).to_be_visible()


