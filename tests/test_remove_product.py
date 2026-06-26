from playwright.sync_api import Page, expect


def test_remove_product(page: Page, logged_in_user, add_product_to_cart, remove_product):
    expect(page.locator(".cart_item")).to_have_count(0)
