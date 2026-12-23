from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.elements = {
            "Username": page.get_by_placeholder("Username"),
            "Password": page.get_by_placeholder("Password"),
            "Login": page.get_by_role("button", name="Login"),
            "Error message": page.locator("[data-test='error']"),
        }

    def open(self):
        self.page.goto("https://www.saucedemo.com")