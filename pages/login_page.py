from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.products_page import ProductsPage
from locators.login_locators import LoginLocators

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.elements = {
            "Username": page.locator(LoginLocators.USERNAME),
            "Password": page.locator(LoginLocators.PASSWORD),
            "Login": page.locator(LoginLocators.LOGIN_BUTTON),
            "Error message": page.locator(LoginLocators.ERROR_MESSAGE),
        }

    def open(self):
        self.page.goto("https://www.saucedemo.com")