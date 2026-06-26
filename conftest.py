import pytest
from playwright.sync_api import sync_playwright, expect,Page
from pages.saucedemo_login_page import LoginPage
from pages.saucedemo_inventory_page import InventoryPage
from pages.saucedemo_cart_page import SauceDemoCart



@pytest.fixture
def logged_in_user(page):
    login_page = LoginPage(page)
    page.goto("https://www.saucedemo.com/")
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login_button()


@pytest.fixture
def add_product_to_cart(page):
    inventory_page = InventoryPage(page)
    inventory_page.product_sort("za")
    inventory_page.add_product(0)
    expect(page.locator("[data-test=\"shopping-cart-link\"]")).to_be_visible()
    inventory_page.cart_button()


@pytest.fixture
def remove_product(page):
    cart_page = SauceDemoCart(page)
    expect(page.locator(".cart_item")).to_have_count(1)
    expect(page.locator("[data-test=\"cart-list\"]")).to_be_visible()
    cart_page.remove_product_from_cart()