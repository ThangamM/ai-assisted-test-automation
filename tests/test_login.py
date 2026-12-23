from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_successful_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.enter_text("Username", "standard_user")
    login_page.enter_text("Password", "secret_sauce")
    login_page.click("Login")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_login_with_wrong_password(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.enter_text("Username", "standard_user")
    login_page.enter_text("Password", "wrong_password")
    login_page.click("Login")
    login_page.check_text("Error message", "do not match")