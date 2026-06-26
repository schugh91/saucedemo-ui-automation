from playwright.sync_api import Page, expect
from pages.saucedemo_login_page import LoginPage

def test_invalid_login(page: Page) -> None:
    login_page = LoginPage(page)
    page.goto("https://www.saucedemo.com/")
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce123")
    login_page.click_login_button()
    expect(page.locator("[data-test=\"error\"]")).to_be_visible()
