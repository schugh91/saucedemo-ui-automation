from playwright.sync_api import Page, expect


def test_login(page: Page,logged_in_user) -> None:
    expect(page.get_by_text("Products")).to_be_visible()

