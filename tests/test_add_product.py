from playwright.sync_api import Page, expect


def test_add_product(page: Page,logged_in_user, add_product_to_cart) -> None:
    expect(page.locator("[data-test=\"cart-list\"]")).to_be_visible()
