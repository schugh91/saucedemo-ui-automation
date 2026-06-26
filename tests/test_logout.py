from playwright.sync_api import Page, expect
from pages.saucedemo_login_page import LoginPage


def test_logout(page: Page, logged_in_user) -> None:
    login_page = LoginPage(page)
    login_page.logout_saucedemo()
    expect(page.locator("[data-test='login-button']")).to_be_visible()